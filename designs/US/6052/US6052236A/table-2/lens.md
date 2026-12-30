# Beam shaping lens for a laser diode, 1 element, 3.057 and 3.2 mm

- lens: US6052236A/table-2
- source: US6052236A
- example: Table 2 in text.md
- type: laser lens
- elements: 1
- surfaces: sphere, conic, toroid
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.67
- reading: AI

## Description

A single glass lens by Matsushita that turns the light of a laser diode into a narrow oval beam, for
scanners that read bar codes. The front face is a cylinder and the back face an asphere that is
round about the axis. The beam closes slowly in x and opens slightly in y, so it stays narrow over a
depth of 170 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 670 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. x is the direction in
  which the laser light opens most.

## System

- Object at a distance of 0.5 from surface 1.
- Stop: surface 5.
- Aperture: 0.68 mm diameter at the stop.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.25 | 1.49 | cover glass of the laser |
| 2 | sphere | infinity | 1.175 | air |  |
| 3 | toroid | y: infinity, x: 20.5 | 2 | 1.511567 | element 1 |
| 4 | even asphere | -1.637 | 3 | air | asphere |
| 5 | sphere | infinity | 83 | air | aperture, stop, to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K |
|---|---|
| 4 | -0.57272 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length | x direction | 3.057 | mm | 0.006 | printed | Table 2 in text.md |
| fy | focal length | y direction | 3.2 | mm | 0.006 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The working distance of 1.925 mm goes from the laser to the lens and includes the cover glass.
  Where the cover glass stands in it is not printed; it has no effect. Here it is 0.5 mm from the
  laser.
- The laser starts 0.005 mm further back in one direction than in the other. This is left out.
- The distance from the aperture to the place of use is printed as 83 to 250 mm; 83 mm is the last
  thickness.
- The table was read by an AI from the text of the patent and traced before it was taken.

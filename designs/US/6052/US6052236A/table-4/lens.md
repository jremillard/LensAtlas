# Beam shaping lens for a laser diode, 1 element, 2.5 and 3.2 mm

- lens: US6052236A/table-4
- source: US6052236A
- example: Table 4 in text.md
- type: laser lens
- elements: 1
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.67
- reading: AI

## Description

A single glass lens by Matsushita that turns the light of a laser diode into a narrow oval beam, for
scanners that read bar codes. Both faces have different curves in x and y: the front is a saddle,
the back a barrel. The beam closes slowly in x and opens slightly in y, so it stays narrow over a
depth of 170 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 670 nm.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. x is the direction in
  which the laser light opens most. Kx and Ky are the usual conic constants of the two curves.

## System

- Object at a distance of 0.5 from surface 1.
- Stop: surface 5.
- Aperture: 0.7 mm diameter at the stop.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.25 | 1.49 | cover glass of the laser |
| 2 | sphere | infinity | 0.961 | air |  |
| 3 | toroid | y: -5.254, x: 2.584 | 2 | 1.51219 | element 1 |
| 4 | toroid | y: -1.41, x: -1.873 | 3 | air |  |
| 5 | sphere | infinity | 83 | air | aperture, stop, to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | Kx | Ky |
|---|---|---|
| 3 | -24.2831 | 0 |
| 4 | 0 | -0.444445 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length | x direction | 2.5 | mm | 0.006 | printed | Table 4 in text.md |
| fy | focal length | y direction | 3.2 | mm | 0.006 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The working distance of 1.711 mm goes from the laser to the lens and includes the cover glass.
  Where the cover glass stands in it is not printed; it has no effect. Here it is 0.5 mm from the
  laser.
- The laser starts 0.005 mm further back in one direction than in the other. This is left out.
- The distance from the aperture to the place of use is printed as 83 to 250 mm; 83 mm is the last
  thickness.
- The front face has the conic constant -24.2831 for its curve in x, the back face -0.444445 for its
  curve in y. The other two curves are circles.
- The table was read by an AI from the text of the patent and traced before it was taken.

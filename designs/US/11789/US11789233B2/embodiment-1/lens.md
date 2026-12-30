# Wide-angle lens for laser ranging, 3.46 mm, 940 nm

- lens: US11789233B2/embodiment-1
- source: US11789233B2
- example: Table 1 in text.md
- type: lidar lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.46
- wavelength_um: 0.94
- reading: AI

## Description

Very fast wide-angle lens for a laser distance sensor (lidar) at 940 nm, with one glass lens or two
and plastic aspheric lenses. By Jenoptik Optical Systems GmbH, from the patent "Objective, use of an
objective, measurement system comprising an objective and use of a bi-aspherical plastic lens in an
objective". The light meets the image nearly at right angles, so a narrow color filter can stand in
front of the sensor. It can also project a laser pattern.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 940 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: 5.4033 mm diameter at the stop.
- Field: image heights up to 5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.77 | 1.132 | 1.5084 | element 1 |
| 2 | 4.982 | 4.616 | air |  |
| 3 | -322.4 | 1.061 | 1.523 | element 2, asphere |
| 4 | 7.544 | 2.2 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 7.268 | 1.878 | element 3 |
| 7 | -7.848 | 0.2289 | air |  |
| 8 | 7.989 | 5.179 | 1.523 | element 4, asphere |
| 9 | 15.86 | 1.308 | air | asphere |
| 10 | 6.849 | 1.508 | 1.523 | element 5, asphere |
| 11 | 40 | 3.3 | air | to the image, asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.8929E-03 | -1.3862E-04 | 5.6479E-06 | -2.9882E-07 | 7.5065E-09 | 0 | 0 |
| 4 | 0 | 3.8511E-03 | -1.1177E-07 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.9215E-04 | 1.1981E-05 | -9.0353E-07 | 4.9619E-08 | -2.143E-09 | 5.1996E-11 | -5.9086E-13 |
| 9 | 0 | -1.4834E-03 | 2.104E-05 | 2.441E-06 | -1.8093E-07 | 3.5743E-09 | -1.2977E-11 | -1.5515E-13 |
| 10 | 0 | -1.9231E-03 | -7.9651E-05 | 1.8942E-06 | 0 | 0 | 0 | 0 |
| 11 | 0 | 1.9405E-03 | -4.5728E-04 | 4.7035E-05 | -2.4843E-06 | 4.3636E-08 | 1.4519E-09 | -4.8891E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 940 nm | 3.46 | mm | 0.02 | printed | Table 1 in text.md |
| f1 | focal length of lens 1, alone in air | at 940 nm | -13.45 | mm | 0.05 | printed | Table 1 in text.md |
| f2 | focal length of lens 2, alone in air | at 940 nm | -14.08 | mm | 0.05 | printed | Table 1 in text.md |
| f3 | focal length of lens 3, alone in air | at 940 nm | 8.94 | mm | 0.05 | printed | Table 1 in text.md |
| f4 | focal length of lens 4, alone in air | at 940 nm | 25.11 | mm | 0.05 | printed | Table 1 in text.md |
| f5 | focal length of lens 5, alone in air | at 940 nm | 15.56 | mm | 0.05 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices for the d line: 1.5168 (Glass 1), 1.5300 (Polymer 1 to 3), 1.9037
  (Glass 2). Its focal lengths belong to the design wavelength of 940 nm, which the text names. With
  the printed indices all of them come out 1.5 to 3 percent short and the image 0.2 to 0.3 mm in
  front of its place.
- The indices in the table are therefore calculated from the printed focal lengths of the single
  lenses. One value for each material fits all lenses of all four examples: 1.5084, 1.523 and 1.878.
  The focal length (3.459) and the image place then follow too.
- Beams through 95 percent of the stop at 0, 20, 40, 60 degrees meet within 0.005 mm (rms) at the
  printed image plane.
- The free radii of the lenses are printed in the patent. The aperture above is the printed free
  radius of the diaphragm; the text asks for F/1.3 or faster.
- The table was read by an AI from the text of the patent and traced before it was taken.

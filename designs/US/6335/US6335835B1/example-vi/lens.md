# Single-use camera lens, 2 elements, 23.58 mm, f/8

- lens: US6335835B1/example-vi
- source: US6335835B1
- example: Example VI, table VI, in text.md
- type: single-use camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.58
- f_number: 8
- half_field_deg: 34.38
- wavelength_um: 0.5876
- reading: AI

## Description

A single-use camera lens by Fuji Photo Film Co., Ltd. from the patent "Taking lens for fixed-focus
photographic camera". It has 2 elements and 2 aspheric surfaces. The focal length is 23.58 mm at
f/8, with a half field of 34.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.499 | 1.5 | 1.492 / 57.5 | element 1 |
| 2 | 3.377 | 0.55 | air | asphere |
| 3 | infinity | 0.44 | air | stop |
| 4 | -71.981 | 0.81 | 1.492 / 57.5 | element 2 |
| 5 | -12.613 | 19.76 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.0086 | -1.568E-03 | 6.0603E-03 | -3.3361E-03 | 6.9803E-04 |
| 5 | 3.3972 | -1.2405E-03 | -2.2039E-04 | 3.9334E-05 | -1.1036E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.58 | mm | 0.0943 | printed | Example VI, table VI, in text.md |
| bf | paraxial focus from the last surface |  | 19.76 | mm | 0.03 | printed | Example VI, table VI, in text.md |
| f_element1 | focal length of the first element | surfaces 1 and 2 | 64.58 | mm | 0.258 | printed | below table VI in text.md |
| f_element2 | focal length of the second element | surfaces 4 and 5 | 30.95 | mm | 0.124 | printed | below table VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is bent: the last line of the table (Lp) gives it a radius of -145.7 mm. It is bent in
  one direction only, so the image surface is a cylinder. The text does not say more than "in a
  direction of film movement". The file gives a flat image.
- **Doubtful values:** the conic constants. Table I prints the same lens with -0.0086 and -3.3972,
  this table with 0.0086 and 3.3972.
- Printed half diameters of the surfaces in mm: 2.21, 1.44, 1.26, 1.34, 1.65.
- The table was read by an AI from the text of the patent and traced before it was taken.

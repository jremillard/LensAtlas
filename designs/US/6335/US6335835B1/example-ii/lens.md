# Single-use camera lens, 2 elements, 23.58 mm, f/8

- lens: US6335835B1/example-ii
- source: US6335835B1
- example: Example II, table II, in text.md
- type: single-use camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.58
- f_number: 8
- half_field_deg: 34.53
- wavelength_um: 0.5876
- reading: AI

## Description

A single-use camera lens by Fuji Photo Film Co., Ltd. from the patent "Taking lens for fixed-focus
photographic camera". It has 2 elements and 2 aspheric surfaces. The focal length is 23.58 mm at
f/8, with a half field of 34.53 degrees.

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
- Half field: 34.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.469 | 2.25 | 1.492 / 57.5 | element 1 |
| 2 | 3.957 | 0.53 | air | asphere |
| 3 | infinity | 0.59 | air | stop |
| 4 | -17.302 | 0.9 | 1.492 / 57.5 | element 2 |
| 5 | -6.921 | 19.74 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.6258E-03 | 1.5972E-03 | -7.4037E-04 | 1.9322E-04 |
| 5 | 0 | -1.0236E-03 | -8.1246E-04 | 2.1425E-04 | -2.9384E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.58 | mm | 0.0943 | printed | Example II, table II, in text.md |
| bf | paraxial focus from the last surface |  | 19.74 | mm | 0.03 | printed | Example II, table II, in text.md |
| f_element1 | focal length of the first element | surfaces 1 and 2 | 156.09 | mm | 0.624 | printed | below table II in text.md |
| f_element2 | focal length of the second element | surfaces 4 and 5 | 22.79 | mm | 0.0912 | printed | below table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is bent: the last line of the table (Lp) gives it a radius of -145.7 mm. It is bent in
  one direction only, so the image surface is a cylinder. The text does not say more than "in a
  direction of film movement". The file gives a flat image.
- **Misprint corrected:** the term X_3 of surface S4 is printed as 2.1425 x 10^-5. With 2.1425 x
  10^-4, the size it has in example III, the axis rays at f/8 meet within 0.14 mm; as printed they
  miss by 1.1 mm.
- Example I is left out: its table repeats the lens of example VI, which does not have the element
  focal lengths printed for example I (90.78 and 25.34 mm).
- Printed half diameters of the surfaces in mm: 2.62, 1.43, 1.23, 1.48, 1.82.
- The table was read by an AI from the text of the patent and traced before it was taken.

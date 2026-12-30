# Single-use camera lens, 2 elements, 23.58 mm, f/8

- lens: US6335835B1/example-v
- source: US6335835B1
- example: Example V, table V, in text.md
- type: single-use camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.58
- f_number: 8
- half_field_deg: 34.31
- wavelength_um: 0.5876
- reading: AI

## Description

A single-use camera lens by Fuji Photo Film Co., Ltd. from the patent "Taking lens for fixed-focus
photographic camera". It has 2 elements and 2 aspheric surfaces. The focal length is 23.58 mm at
f/8, with a half field of 34.31 degrees.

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
- Half field: 34.31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.887 | 2.92 | 1.492 / 57.5 | element 1 |
| 2 | 4.289 | 0.5 | air | asphere |
| 3 | infinity | 0.51 | air | stop |
| 4 | -19.701 | 1.3 | 1.492 / 57.5 | element 2 |
| 5 | -7.342 | 18.86981 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -6.7358E-05 | 4.6896E-03 | -2.6625E-03 | 6.0308E-04 |
| 5 | 0.7502 | -1.8646E-03 | -1.3987E-04 | -7.6844E-06 | -2.1119E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.58 | mm | 0.0943 | printed | Example V, table V, in text.md |
| f_element1 | focal length of the first element | surfaces 1 and 2 | 116.7 | mm | 1.52 | printed | below table V in text.md |
| f_element2 | focal length of the second element | surfaces 4 and 5 | 23.24 | mm | 0.302 | printed | below table V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is bent: the last line of the table (Lp) gives it a radius of -145.7 mm. It is bent in
  one direction only, so the image surface is a cylinder. The text does not say more than "in a
  direction of film movement". The file gives a flat image.
- **Doubtful values:** the last space is printed as 1.72 and is certainly wrong (the sharp image is
  18.9 mm behind the lens), and the focal lengths of the second element and of the whole lens come
  out 1.1 % and 0.5 % shorter than printed.
- Printed half diameters of the surfaces in mm: 2.94, 1.4, 1.18, 1.56, 1.98.
- The table was read by an AI from the text of the patent and traced before it was taken.

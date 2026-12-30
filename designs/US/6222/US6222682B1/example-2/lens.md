# Camera lens, 2 elements, 3.822 mm, f/2.8

- lens: US6222682B1/example-2
- source: US6222682B1
- example: Example 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.822
- f_number: 2.8
- half_field_deg: 29.55
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 3.822 mm at f/2.8, with a half field of 29.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20 | 1.95 | 1.49194 / 57.8 | element 1, asphere |
| 2 | 1.954 | 0.79 | air | asphere |
| 3 | infinity | 0 | air | aperture plate |
| 4 | 1.32 | 2.26 | 1.525 / 56 | element 2, asphere |
| 5 | -10.669 | 0.05 | air | asphere |
| 6 | infinity | 1 | air | stop |
| 7 | infinity | 1.95 | 1.51633 / 64.2 | plate |
| 8 | infinity | 1.2466 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 7.067572E-03 | -3.64284E-04 |
| 2 | -0.7108855 | 9.450419E-03 | 1.246843E-02 |
| 4 | -0.3692356 | -2.297919E-02 | 4.914827E-03 |
| 5 | 0 | 4.650462E-02 | 7.321352E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.822 | mm | 0.0153 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.2466 | mm | 0.022932 | printed | Example 2 in text.md |
| element_1 | focal length of element 1 |  | -3.52 | mm | 0.0141 | printed | Example 2 in text.md |
| element_2 | focal length of element 2 |  | 2.39 | mm | 0.00956 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 1.0000 for the space behind the aperture plate (surface 3). Used here: 0, as in
  examples 3 and 4. Then the focal length comes out as 3.823 and the focus falls on the CCD (1.248,
  printed 1.2466); with 1.0000 they are 2.63 and 0.44.
- The table was read by an AI from the text of the patent and traced before it was taken.

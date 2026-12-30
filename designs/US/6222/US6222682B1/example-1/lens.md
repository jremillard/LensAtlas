# Camera lens, 2 elements, 3.824 mm, f/2.8

- lens: US6222682B1/example-1
- source: US6222682B1
- example: Example 1 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.824
- f_number: 2.8
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 3.824 mm at f/2.8, with a half field of 30.2 degrees.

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
- Half field: 30.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20 | 1.5 | 1.49194 / 57.8 | element 1, asphere |
| 2 | 3.368 | 0.8 | air | asphere |
| 3 | infinity | 1.5 | air | aperture plate |
| 4 | 4.782 | 2.2 | 1.49194 / 57.8 | element 2, asphere |
| 5 | -2.495 | 0 | air | asphere |
| 6 | infinity | 1 | air | stop |
| 7 | infinity | 1.95 | 1.51633 / 64.2 | plate |
| 8 | infinity | 3.3574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.677496E-02 | -3.582283E-03 | 4.450087E-04 | -2.359879E-05 |
| 2 | 4.195393 | 5.203218E-02 | -6.019565E-04 | 2.687157E-03 | 1.41409E-03 |
| 4 | 0.0885773 | 7.913814E-03 | 3.195183E-03 | 2.726768E-04 | -2.037007E-06 |
| 5 | -0.940646 | 8.471107E-03 | 1.139263E-03 | -1.919901E-03 | 2.143458E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.824 | mm | 0.0153 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 3.3574 | mm | 0.04 | printed | Example 1 in text.md |
| element_1 | focal length of element 1 |  | -5.74 | mm | 0.023 | printed | Example 1 in text.md |
| element_2 | focal length of element 2 |  | 3.7 | mm | 0.05 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The CCD stands 0.036 mm behind the paraxial focus of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

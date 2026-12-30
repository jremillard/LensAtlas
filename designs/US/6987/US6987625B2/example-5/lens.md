# Camera lens, 3 elements, 5.14 mm, f/2.8

- lens: US6987625B2/example-5
- source: US6987625B2
- example: Example 5 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.14
- f_number: 2.8
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Imaging lens system". It has 3 elements and 6
aspheric surfaces. The focal length is 5.14 mm at f/2.8, with a half field of 30.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.493 | 1.1 | 1.525 / 56 | stop, asphere |
| 2 | 2.636 | 0.68 | air | asphere |
| 3 | -3.491 | 1.1 | 1.525 / 56 | element 2, asphere |
| 4 | -1.721 | 0.29 | air | asphere |
| 5 | -4.311 | 0.7 | 1.585 / 30 | element 3, asphere |
| 6 | 12.311 | 0.9 | air | asphere |
| 7 | infinity | 0.5 | 1.517 / 64 | plate |
| 8 | infinity | 0.5952481 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.159 | 4.5318641E-02 | 2.2694786E-02 | 0 | 0 |
| 2 | 4.7197 | 3.622459E-02 | -5.2219612E-02 | 9.6692741E-02 | 0 |
| 3 | 0 | -6.7798632E-02 | 0 | 0 | 0 |
| 4 | -0.9476 | -2.0856033E-03 | 9.2372441E-03 | 0 | 0 |
| 5 | 0 | 1.4251256E-03 | 8.615364E-04 | 0 | 0 |
| 6 | 0 | -1.8960241E-02 | -2.7002193E-03 | 8.3701156E-04 | -9.0957841E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0206 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

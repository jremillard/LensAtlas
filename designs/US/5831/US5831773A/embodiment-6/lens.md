# Zoom lens, 11 elements, 0.9196 to 1.73881 mm, f/4.2

- lens: US5831773A/embodiment-6
- source: US5831773A
- example: TABLE 7 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 0.9196 to 1.73881
- f_number: 4.2
- half_field_deg: 53.4 to 36.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 0.9196 to 1.73881 mm at f/4.2, with a half field of 53.4 to 36.85
degrees. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d7 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 4.2 | 53.4 | 1.81521 | 2.37287 |
| 2 | 1.49254 | infinity | 4.2 | not given | 0.46257 | 3.05814 |
| 3 | 1.73881 | infinity | 4.2 | 36.85 | 0.07361 | 3.40078 |
| 4 | 0.98231 | 37.9626 | not given | not given | 1.88887 | 2.373074 |
| 5 | 1.4661 | 57.6641 | not given | not given | 0.51192 | 3.058313 |
| 6 | 1.708 | 67.5149 | not given | not given | 0.11597 | 3.400936 |
| 7 | 0.9196 | 6.1871 | not given | not given | 2.17342 | 2.379195 |
| 8 | 1.3203 | 6.1871 | not given | not given | 0.82078 | 3.072295 |
| 9 | 1.5094 | 6.1871 | not given | not given | 0.43182 | 3.420025 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8029 | 0.1269 | 1.804109 / 46.54 | element 1 |
| 2 | 0.9036 | 1.0448 | air | asphere |
| 3 | -10.4928 | 0.1194 | 1.804109 / 46.54 | element 2 |
| 4 | 1.4383 | 0.2985 | 1.5168 / 64.1 | element 3 |
| 5 | 3.1359 | 0.0515 | air |  |
| 6 | 2.1875 | 0.3881 | 1.79504 / 28.56 | element 4 |
| 7 | -12.3135 | d7 | air |  |
| 8 | 2.402 | 0.2239 | 1.58913 / 61.09 | element 5 |
| 9 | -18.4623 | 0.0075 | air |  |
| 10 | 2.1872 | 0.1642 | 1.51823 / 58.9 | element 6 |
| 11 | 22.0176 | 0.1119 | air |  |
| 12 | infinity | 0.1119 | air | stop |
| 13 | 20.0868 | 0.6875 | 1.5168 / 64.1 | element 7 |
| 14 | -0.8727 | 0.1791 | 1.79631 / 40.9 | element 8 |
| 15 | 2.8511 | 0.1045 | air |  |
| 16 | -3.7285 | 0.194 | 1.58913 / 61.09 | element 9 |
| 17 | -1.4506 | 0.0075 | air |  |
| 18 | 4.6526 | 0.097 | 1.80384 / 33.89 | element 10 |
| 19 | 1.5765 | 0.4104 | 1.48749 / 70.41 | element 11 |
| 20 | -1.493 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8424 | 4.8266E-02 | 7.638E-03 | 8.9927E-03 | 5.8172E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.37287 | mm | 0.004 | printed | TABLE 7 in text.md |
| f_2 | focal length | position 2 | 1.49254 | mm | 0.00597 | printed | TABLE 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 3.05814 | mm | 0.004 | printed | TABLE 7 in text.md |
| f_3 | focal length | position 3 | 1.73881 | mm | 0.00696 | printed | TABLE 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 3.40078 | mm | 0.004 | printed | TABLE 7 in text.md |
| image_4 | image distance from the last surface | position 4 | 2.37313 | mm | 0.003 | printed | TABLE 7 in text.md |
| image_5 | image distance from the last surface | position 5 | 3.0584 | mm | 0.003 | printed | TABLE 7 in text.md |
| image_6 | image distance from the last surface | position 6 | 3.40104 | mm | 0.003 | printed | TABLE 7 in text.md |
| image_7 | image distance from the last surface | position 7 | 2.37925 | mm | 0.003 | printed | TABLE 7 in text.md |
| image_8 | image distance from the last surface | position 8 | 3.07239 | mm | 0.003 | printed | TABLE 7 in text.md |
| image_9 | image distance from the last surface | position 9 | 3.42014 | mm | 0.003 | printed | TABLE 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1 (at the wide end). They are kept here, read as
  mm.
- The printed magnifications of the near positions (-0.025, -0.025, -0.025, -0.12159, -0.18147,
  -0.21142) are 1 to 6 percent smaller than those of the trace; the printed image distances agree
  with the trace.
- A flare stop that moves by itself is -0.00028, 0.31315 and 0.53703 behind surface 20 at the three
  focal lengths. It has no row here.
- The table was read by an AI from the text of the patent and traced before it was taken.

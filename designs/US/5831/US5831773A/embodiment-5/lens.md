# Zoom lens, 11 elements, 0.92126 to 1.73881 mm, f/4.09

- lens: US5831773A/embodiment-5
- source: US5831773A
- example: TABLE 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 0.92126 to 1.73881
- f_number: 4.09
- half_field_deg: 53.4 to 36.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 0.92126 to 1.73881 mm at f/4.09, with a half field of 53.4 to 36.85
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
| 1 | 1 | infinity | 4.09 | 53.4 | 1.72445 | 2.19369 |
| 2 | 1.49254 | infinity | 4.09 | not given | 0.44256 | 2.87235 |
| 3 | 1.73881 | infinity | 4.09 | 36.85 | 0.07395 | 3.2116 |
| 4 | 0.9822 | 37.9975 | not given | not given | 1.79493 | 2.194081 |
| 5 | 1.466 | 57.699 | not given | not given | 0.48979 | 2.872766 |
| 6 | 1.7079 | 67.5498 | not given | not given | 0.11449 | 3.212124 |
| 7 | 0.92126 | 6.4874 | not given | not given | 2.05653 | 2.19932 |
| 8 | 1.3237 | 6.4874 | not given | not given | 0.77465 | 2.884751 |
| 9 | 1.5139 | 6.4874 | not given | not given | 0.40604 | 3.22849 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6177 | 0.1269 | 1.804109 / 46.54 | element 1 |
| 2 | 0.919 | 1.0448 | air | asphere |
| 3 | -10.0327 | 0.1194 | 1.804109 / 46.54 | element 2 |
| 4 | 1.4223 | 0.3358 | 1.5168 / 64.1 | element 3 |
| 5 | 2.833 | 0.0758 | air |  |
| 6 | 2.2351 | 0.3731 | 1.79504 / 28.56 | element 4 |
| 7 | -12.3733 | d7 | air |  |
| 8 | 1.6424 | 0.209 | 1.58913 / 61.09 | element 5 |
| 9 | -20.0567 | 0.0075 | air |  |
| 10 | 2.6478 | 0.1642 | 1.58913 / 61.09 | element 6 |
| 11 | 7.1155 | 0.1119 | air |  |
| 12 | infinity | 0.1119 | air | stop |
| 13 | 7.7041 | 0.597 | 1.5168 / 64.1 | element 7 |
| 14 | -0.8629 | 0.2537 | 1.79631 / 40.9 | element 8 |
| 15 | 3.5508 | 0.0522 | air |  |
| 16 | 15.5955 | 0.1306 | 1.80384 / 33.89 | element 9 |
| 17 | 1.3408 | 0.3731 | 1.48749 / 70.41 | element 10 |
| 18 | -1.5376 | 0.0075 | air |  |
| 19 | -45.2286 | 0.2015 | 1.58913 / 61.09 | element 11 |
| 20 | -2.0269 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8404 | 4.83843E-02 | 6.62965E-03 | 1.17219E-02 | 4.02415E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.19369 | mm | 0.004 | printed | TABLE 6 in text.md |
| f_2 | focal length | position 2 | 1.49254 | mm | 0.00597 | printed | TABLE 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.87235 | mm | 0.004 | printed | TABLE 6 in text.md |
| f_3 | focal length | position 3 | 1.73881 | mm | 0.00696 | printed | TABLE 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 3.2116 | mm | 0.004 | printed | TABLE 6 in text.md |
| image_4 | image distance from the last surface | position 4 | 2.19393 | mm | 0.003 | printed | TABLE 6 in text.md |
| image_5 | image distance from the last surface | position 5 | 2.87253 | mm | 0.003 | printed | TABLE 6 in text.md |
| image_6 | image distance from the last surface | position 6 | 3.21183 | mm | 0.003 | printed | TABLE 6 in text.md |
| image_7 | image distance from the last surface | position 7 | 2.19917 | mm | 0.003 | printed | TABLE 6 in text.md |
| image_8 | image distance from the last surface | position 8 | 2.88452 | mm | 0.003 | printed | TABLE 6 in text.md |
| image_9 | image distance from the last surface | position 9 | 3.22821 | mm | 0.003 | printed | TABLE 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1 (at the wide end). They are kept here, read as
  mm.
- The printed magnifications of the near positions (-0.025, -0.025, -0.025, -0.11779, -0.1758,
  -0.20481) are 1 to 6 percent smaller than those of the trace; the printed image distances agree
  with the trace.
- A flare stop that moves by itself is -0.02293, 0.2905 and 0.43975 behind surface 20 at the three
  focal lengths. It has no row here.
- The table was read by an AI from the text of the patent and traced before it was taken.

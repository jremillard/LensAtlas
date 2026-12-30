# Zoom lens, 10 elements, 1 to 2.84957 mm, f/2.729 to 4.049

- lens: US6124984A/embodiment-5
- source: US6124984A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.84957
- f_number: 2.729 to 4.049
- half_field_deg: 33.055 to 11.795
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical zoom lens system".
It has 10 elements and 1 aspheric surface. The focal length is 1 to 2.84957 mm at f/2.729 to 4.049,
with a half field of 33.055 to 11.795 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.729 | 33.055 | 3.98366 | 0.35397 | 0.389 |
| 2 | 1.76992 | 3.282 | 19.065 | 1.76458 | 1.30802 | 0.389 |
| 3 | 2.84957 | 4.049 | 11.795 | 0.67254 | 2.64587 | 0.389 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.88942 | 0.1947 | 1.8061 / 33.27 | element 1 |
| 2 | 1.5708 | 0.5133 | air |  |
| 3 | -7.3822 | 0.177 | 1.5168 / 64.2 | element 2 |
| 4 | 1.5361 | 0.4602 | 1.84666 / 23.78 | element 3 |
| 5 | 4.0004 | d5 | air |  |
| 6 | infinity | 0.1416 | air | stop |
| 7 | 5.7721 | 0.2832 | 1.835 / 42.97 | element 4 |
| 8 | -12.0993 | 0.0177 | air |  |
| 9 | 1.9667 | 0.9912 | 1.67003 / 47.19 | element 5 |
| 10 | -2.5205 | 0.9735 | 1.84666 / 23.78 | element 6 |
| 11 | 1.5044 | 0.2655 | air |  |
| 12 | 15.9309 | 0.2832 | 1.72342 / 37.99 | element 7 |
| 13 | -6.5485 | 0.0885 | air |  |
| 14 | 2.0489 | 0.354 | 1.702 / 40.18 | element 8 |
| 15 | 15.5822 | d15 | air |  |
| 16 | 13.5012 | 0.2655 | 1.6935 / 53.31 | element 9 |
| 17 | -8.1275 | 0.177 | air | asphere |
| 18 | infinity | 0.5841 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 99 | 8.49548E-02 | 1.43943E-02 | -2.44002E-03 | 9.25524E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.389 | mm | 0.006 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 1.76992 | mm | 0.00708 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.389 | mm | 0.01061952 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 2.84957 | mm | 0.0114 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.389 | mm | 0.01709742 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 1 is printed as 4.48942. The focal length of the first group (f2/|f1| =
  1.069 and f2/fw = 2.51 are printed), all focal lengths and the back focus prove 4.88942.
- K of surface 17 is printed as 100.000 (1 + K); rays over the field agree with it.
- The table was read by an AI from the text of the patent and traced before it was taken.

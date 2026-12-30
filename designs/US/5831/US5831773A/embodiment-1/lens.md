# Zoom lens, 11 elements, 0.93696 to 1.73881 mm, f/4.1

- lens: US5831773A/embodiment-1
- source: US5831773A
- example: TABLE 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 0.93696 to 1.73881
- f_number: 4.1
- half_field_deg: 53.5 to 36.93
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 0.93696 to 1.73881 mm at f/4.1, with a half field of 53.5 to 36.93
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

| position | focal length | object distance | F-number | half field (deg) | d2 | d7 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 4.1 | 53.5 | 1.05048 | 1.74511 | 2.21574 |
| 2 | 1.49254 | infinity | 4.1 | not given | 1.05048 | 0.44748 | 2.88611 |
| 3 | 1.73881 | infinity | 4.1 | 36.93 | 1.05048 | 0.07435 | 3.22128 |
| 4 | 0.97805 | 28.0434 | not given | not given | 1.12169 | 1.74511 | 2.216192 |
| 5 | 1.4588 | 42.817 | not given | not given | 1.09819 | 0.44748 | 2.88651 |
| 6 | 1.6991 | 50.2051 | not given | not given | 1.09144 | 0.07435 | 3.221642 |
| 7 | 0.93696 | 8.0404 | not given | not given | 1.26412 | 1.74511 | 2.220005 |
| 8 | 1.3957 | 12.9658 | not given | not given | 1.19362 | 0.44748 | 2.890252 |
| 9 | 1.6251 | 15.4284 | not given | not given | 1.17335 | 0.07435 | 3.22537 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.8648 | 0.1269 | 1.79631 / 40.9 | element 1 |
| 2 | 0.9283 | d2 | air | asphere |
| 3 | -2159.1581 | 0.1194 | 1.796681 / 45.37 | element 2 |
| 4 | 1.3396 | 0.3731 | 1.51823 / 58.9 | element 3 |
| 5 | 2.6202 | 0.0455 | air |  |
| 6 | 2.0352 | 0.4104 | 1.804581 / 25.5 | element 4 |
| 7 | -47.4379 | d7 | air |  |
| 8 | 1.6846 | 0.209 | 1.58913 / 61.09 | element 5 |
| 9 | -26.3986 | 0.0075 | air |  |
| 10 | 2.5164 | 0.1642 | 1.58913 / 61.09 | element 6 |
| 11 | 9.0428 | 0.1119 | air |  |
| 12 | infinity | 0.1119 | air | stop |
| 13 | 10.0147 | 0.597 | 1.5168 / 64.1 | element 7 |
| 14 | -0.8765 | 0.2537 | 1.79631 / 40.9 | element 8 |
| 15 | 6.2563 | 0.0373 | air |  |
| 16 | -9.245 | 0.1306 | 1.80384 / 33.89 | element 9 |
| 17 | 1.2903 | 0.3731 | 1.48749 / 70.41 | element 10 |
| 18 | -1.4625 | 0.0075 | air |  |
| 19 | -243.0795 | 0.1642 | 1.58913 / 61.09 | element 11 |
| 20 | -1.977 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8856 | 3.728E-02 | 1.8373E-03 | 1.0664E-02 | -7.6614E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.21574 | mm | 0.004 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 1.49254 | mm | 0.00597 | printed | TABLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.88611 | mm | 0.004 | printed | TABLE 1 in text.md |
| f_3 | focal length | position 3 | 1.73881 | mm | 0.00696 | printed | TABLE 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 3.22128 | mm | 0.004 | printed | TABLE 1 in text.md |
| image_4 | image distance from the last surface | position 4 | 2.21619 | mm | 0.003 | printed | TABLE 1 in text.md |
| image_5 | image distance from the last surface | position 5 | 2.88657 | mm | 0.003 | printed | TABLE 1 in text.md |
| image_6 | image distance from the last surface | position 6 | 3.22173 | mm | 0.003 | printed | TABLE 1 in text.md |
| image_7 | image distance from the last surface | position 7 | 2.22002 | mm | 0.003 | printed | TABLE 1 in text.md |
| image_8 | image distance from the last surface | position 8 | 2.89032 | mm | 0.003 | printed | TABLE 1 in text.md |
| image_9 | image distance from the last surface | position 9 | 3.22547 | mm | 0.003 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1 (at the wide end). They are kept here, read as
  mm.
- The printed magnifications of the near positions (-0.03333, -0.03333, -0.03333, -0.1, -0.1, -0.1)
  are 1 to 6 percent smaller than those of the trace; the printed image distances agree with the
  trace.
- A flare stop that moves by itself is -0.02238, 0.1212 and 0.27045 behind surface 20 at the three
  focal lengths. It has no row here.
- The table was read by an AI from the text of the patent and traced before it was taken.

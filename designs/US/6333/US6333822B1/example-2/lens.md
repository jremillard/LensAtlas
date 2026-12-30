# Zoom lens, 8 elements, 39.8981 to 152.4672 mm, f/5 to 12

- lens: US6333822B1/example-2
- source: US6333822B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: infinity
- focal_length_mm: 39.8981 to 152.4672
- f_number: 5 to 12
- half_field_deg: 27.425 to 7.86
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 8
elements and 3 aspheric surfaces. The focal length is 39.8981 to 152.4672 mm at f/5 to 12, with a
half field of 27.425 to 7.86 degrees. The table gives 7 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39.8981 | 5 | 27.425 | 1.3 | 17.1109 | 11.2099 |
| 2 | 58.6884 | 6.88 | 19.495 | 5.0934 | 11.4627 | 25.0647 |
| 3 | 73.1915 | 8.08 | 15.92 | 8.2545 | 8.7951 | 34.5709 |
| 4 | 88.9449 | 9.18 | 13.25 | 11.5738 | 6.6222 | 43.9251 |
| 5 | 107.2166 | 10.32 | 11.09 | 14.7622 | 4.6728 | 54.1517 |
| 6 | 126.8367 | 11.13 | 9.415 | 18.6865 | 2.8048 | 63.13 |
| 7 | 152.4672 | 12 | 7.86 | 22.796 | 0.7641 | 74.0611 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.216 | 3.5 | 1.497 / 81.61 | element 1 |
| 2 | -33.8062 | 0.8 | 1.7495 / 35.04 | element 2 |
| 3 | -65.343 | d3 | air |  |
| 4 | -17.4773 | 0.8 | 1.8061 / 40.73 | element 3 |
| 5 | 6.6145 | 3 | 1.8061 / 33.27 | element 4 |
| 6 | -751.7838 | 1.7 | air |  |
| 7 | infinity | 1.9 | air | stop |
| 8 | 28.2598 | 3.8 | 1.5145 / 63.05 | element 5, asphere |
| 9 | -6.6027 | 0.8 | 1.7495 / 35.04 | element 6 |
| 10 | -10.3878 | d10 | air |  |
| 11 | -137.572 | 2.8 | 1.68893 / 31.16 | element 7, asphere |
| 12 | -31.0043 | 4.5 | air | asphere |
| 13 | -12.1228 | 1 | 1.755 / 52.32 | element 8 |
| 14 | 1000.002 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 10 | -1.1387E-04 | 1.709E-07 | -8.6011E-09 | 8.3707E-10 |
| 11 | 0 | 3.4195E-05 | -2.2486E-07 | 7.8689E-09 | -1.2675E-10 |
| 12 | 0 | -6.5248E-06 | -3.1778E-07 | 9.1662E-09 | -1.3875E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.8981 | mm | 0.16 | printed | Example 2, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.2099 | mm | 0.2393886 | printed | Example 2, in text.md |
| f_2 | focal length | position 2 | 58.6884 | mm | 0.235 | printed | Example 2, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.0647 | mm | 0.3521304 | printed | Example 2, in text.md |
| f_3 | focal length | position 3 | 73.1915 | mm | 0.293 | printed | Example 2, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 34.5709 | mm | 0.439149 | printed | Example 2, in text.md |
| f_4 | focal length | position 4 | 88.9449 | mm | 0.356 | printed | Example 2, in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 43.9251 | mm | 0.5336694 | printed | Example 2, in text.md |
| f_5 | focal length | position 5 | 107.2166 | mm | 0.429 | printed | Example 2, in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 54.1517 | mm | 0.6432996 | printed | Example 2, in text.md |
| f_6 | focal length | position 6 | 126.8367 | mm | 0.507 | printed | Example 2, in text.md |
| bf_6 | paraxial focus from the last surface | position 6 | 63.13 | mm | 0.7610202 | printed | Example 2, in text.md |
| f_7 | focal length | position 7 | 152.4672 | mm | 0.61 | printed | Example 2, in text.md |
| bf_7 | paraxial focus from the last surface | position 7 | 74.0611 | mm | 0.9148032 | printed | Example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

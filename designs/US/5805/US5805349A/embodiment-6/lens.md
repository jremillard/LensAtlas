# Retrofocus wide-angle lens, 12 elements, 1 mm, f/2.88

- lens: US5805349A/embodiment-6
- source: US5805349A
- example: Sixth Embodiment in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 1 to 1.0561
- f_number: 2.88
- half_field_deg: 52.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus type lens". It has 12 elements and 1
aspheric surface. The focal length is 1 to 1.0561 mm at f/2.88, with a half field of 52.7 degrees.
The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d9 | d21 |
|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 2.88 | 52.7 | 0.79702 | 2.31321 |
| 2 | 1.0052 | 39.1645 | not given | not given | 0.7669 | 2.343502 |
| 3 | 1.0184 | 10.8576 | not given | not given | 0.69217 | 2.421191 |
| 4 | 1.0561 | 3.3949 | not given | not given | 0.48909 | 2.648358 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.076 | 0.1269 | 1.796681 / 45.37 | element 1 |
| 2 | 0.7254 | 0.7463 | air | asphere |
| 3 | 24.8524 | 0.1343 | 1.772789 / 49.45 | element 2 |
| 4 | 2.617 | 0.2239 | air |  |
| 5 | -12.5136 | 0.1194 | 1.804109 / 46.54 | element 3 |
| 6 | 1.3827 | 0.3731 | 1.5168 / 64.1 | element 4 |
| 7 | 94.947 | 0.0075 | air |  |
| 8 | 2.1886 | 0.3358 | 1.79504 / 28.56 | element 5 |
| 9 | -4.1489 | d9 | air |  |
| 10 | 18.3774 | 0.1642 | 1.4645 / 65.77 | element 6 |
| 11 | -2.5065 | 0.0075 | air |  |
| 12 | 1.3969 | 0.3731 | 1.4645 / 65.77 | element 7 |
| 13 | -1.2591 | 0.1493 | 1.796681 / 45.37 | element 8 |
| 14 | 5.1811 | 0.1493 | air |  |
| 15 | infinity | 0.1119 | air | stop |
| 16 | 5.2047 | 0.3731 | 1.796681 / 45.37 | element 9 |
| 17 | 1.4335 | 0.2985 | 1.51823 / 58.9 | element 10 |
| 18 | -1.6205 | 0.0075 | air |  |
| 19 | 4.0487 | 0.0746 | 1.80384 / 33.89 | element 11 |
| 20 | 0.9718 | 0.403 | 1.48749 / 70.41 | element 12 |
| 21 | -2.3739 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5348 | -2.2391E-02 | 1.0792E-02 | 7.081E-03 | -4.552E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Sixth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.31321 | mm | 0.004 | printed | Sixth Embodiment in text.md |
| magnification_3 | magnification | position 3 | -0.089 |  | 0.000534 | printed | Sixth Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 2.3436 | mm | 0.003 | printed | Sixth Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 2.4213 | mm | 0.003 | printed | Sixth Embodiment in text.md |
| image_4 | image distance from the last surface | position 4 | 2.6485 | mm | 0.003 | printed | Sixth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1. They are kept here, read as mm.
- Some printed magnifications of near positions (-0.025, -0.2408) differ by up to 11 percent from
  the trace; the image distances agree.
- The table was read by an AI from the text of the patent and traced before it was taken.

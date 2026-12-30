# Endoscope objective, 12 elements, 1.02204 mm, f/3.9177

- lens: US12066603B2/example-7
- source: US12066603B2
- example: Example 7, in text.md
- type: endoscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.02204 to 1.05587
- f_number: 3.9177 to 3.8814
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Wide-angle optical system including
three lens units of -++ refractive powers, and image pickup apparatus using the same". It has 12
elements and three aspheric surfaces. The focal length is 1.02204 mm at f/3.9177. The second lens
unit moves to focus from a far to a near object, with the outer parts at rest. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.14.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 1.02204 | 3.9177 | 23 | 0.27054 | 1.28822 |
| 2 | 1.05587 | 3.8814 | 3.5 | 1.17354 | 0.38522 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 1.7269 | 0.6987 | air |  |
| 3 | -4.9307 | 0.3 | 1.72916 / 54.68 | element 2 |
| 4 | 4.384 | 0.2021 | air |  |
| 5 | infinity | 0.4 | 1.51633 / 64.14 | plate |
| 6 | infinity | 0.098 | air |  |
| 7 | -26.4786 | 0.4796 | 1.92286 / 18.9 | element 3 |
| 8 | -45.6102 | d8 | air |  |
| 9 | 2.014 | 1.1515 | 1.497 / 81.54 | element 4, asphere |
| 10 | 2.4988 | d10 | air |  |
| 11 | 2.6171 | 0.5364 | 1.78472 / 25.68 | element 5, asphere |
| 12 | 14.2466 | 0.1441 | air | asphere |
| 13 | infinity | 0.1102 | air | stop |
| 14 | 2.9538 | 0.8289 | 1.497 / 81.54 | element 6 |
| 15 | -1.3287 | 0.2711 | 1.883 / 40.76 | element 7 |
| 16 | -2.0378 | 0.0825 | air |  |
| 17 | 9.5107 | 1.2111 | 1.497 / 81.54 | element 8 |
| 18 | -1.7947 | 0.7085 | 1.84666 / 23.78 | element 9 |
| 19 | 2.1692 | 0.1784 | air |  |
| 20 | 10.4491 | 0.5389 | 1.755 / 52.32 | element 10 |
| 21 | -5.2124 | 0.2562 | air |  |
| 22 | 7.9773 | 0.7946 | 1.8061 / 40.92 | element 11 |
| 23 | -26.2995 | 0.4284 | air |  |
| 24 | 5 | 1 | 1.883 / 40.76 | element 12 |
| 25 | infinity | 0.6 | 1.51633 / 64.14 | plate |
| 26 | infinity | 0.044 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 9 | 0 | -7.9705E-03 |
| 11 | -0.8102 | 2.7721E-02 |
| 12 | 0 | 4.0853E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.02204 | mm | 0.00409 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 1.05587 | mm | 0.00422 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.04213 |  | 0.00021 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.223151 |  | 0.0011 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays from object points up to 65 degrees off the axis meet within 1.4 micrometers in the far
  setting and 3.5 in the near one.
- Field: the patent prints an image height of 1.14 mm and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.

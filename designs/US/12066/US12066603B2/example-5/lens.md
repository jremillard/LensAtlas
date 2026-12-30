# Endoscope objective, 11 elements, 0.95516 mm, f/3.9309

- lens: US12066603B2/example-5
- source: US12066603B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.95516 to 0.95802
- f_number: 3.9309 to 3.8269
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Wide-angle optical system including
three lens units of -++ refractive powers, and image pickup apparatus using the same". It has 11
elements and two aspheric surfaces. The focal length is 0.95516 mm at f/3.9309. The second lens unit
moves to focus from a far to a near object, with the outer parts at rest. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.14.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 0.95516 | 3.9309 | 17 | 0.28665 | 1.2671 |
| 2 | 0.95802 | 3.8269 | 3 | 1.04021 | 0.51353 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6062 | 0.37 | 1.883 / 40.76 | element 1 |
| 2 | 1.1634 | 0.6 | air |  |
| 3 | infinity | 0.4 | 1.51633 / 64.14 | plate |
| 4 | infinity | 0.2106 | air |  |
| 5 | -2.9012 | 0.2987 | 1.883 / 40.76 | element 2 |
| 6 | 6.6566 | 0.0969 | air |  |
| 7 | 2.2651 | 0.4862 | 1.6727 / 32.1 | element 3 |
| 8 | 7.9728 | d8 | air |  |
| 9 | 2.1192 | 0.9855 | 1.497 / 81.54 | element 4 |
| 10 | 2.7662 | d10 | air |  |
| 11 | infinity | 0.082 | air | stop |
| 12 | 1.5966 | 0.3119 | 1.883 / 40.76 | element 5, asphere |
| 13 | 1.8942 | 0.0923 | air | asphere |
| 14 | 1.2718 | 0.3 | 1.883 / 40.76 | element 6 |
| 15 | 0.8534 | 1.2563 | 1.51742 / 52.43 | element 7 |
| 16 | -2.5219 | 0.2499 | air |  |
| 17 | 263.2306 | 0.8622 | 1.497 / 81.54 | element 8 |
| 18 | -1.3145 | 0.3172 | 1.92286 / 18.9 | element 9 |
| 19 | 2.8013 | 0.1794 | air |  |
| 20 | 17.9648 | 0.6025 | 1.78472 / 25.68 | element 10 |
| 21 | -2.5539 | 0.0985 | air |  |
| 22 | 4.4647 | 0.4767 | 1.78472 / 25.68 | element 11 |
| 23 | 837.6148 | 0.35 | air |  |
| 24 | infinity | 1.5 | 1.51633 / 64.14 | plate |
| 25 | infinity | 0.0239 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 5.4679E-02 | -7.3153E-02 | 1.8821E-01 | -2.6187E-01 |
| 13 | 0 | 1.1151E-01 | -2.3505E-02 | 4.5913E-02 | -1.4874E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.95516 | mm | 0.00382 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.95802 | mm | 0.00383 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.052812 |  | 0.00026 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.23562 |  | 0.0012 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays from object points up to 65 degrees off the axis meet within 1.9 micrometers in the far
  setting and 3 in the near one.
- Field: the patent prints an image height of 1.14 mm and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.

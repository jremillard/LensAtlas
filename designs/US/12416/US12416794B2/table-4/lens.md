# Close-up lens, 11 elements, 91.6041 mm, f/2.91

- lens: US12416794B2/table-4
- source: US12416794B2
- example: Example 4, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 91.6041
- f_number: 2.91
- half_field_deg: 12.7285
- wavelength_um: 0.5876
- reading: AI

## Description

A close-up lens by Tamron from a patent on lenses that focus from infinity to life size and closer.
It has 11 elements and 3 aspheric surfaces. For a far object it has 91.6041 mm at f/2.91 and a half
field of 12.7285 degrees.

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
- Field: image heights up to 21.633.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d9 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 91.6041 | infinity | 2.91 | 12.7285 | 4.1722 | 23.4275 | 5.5222 | 49.5326 |
| 2 | 50.1114 | 97.45 | 5 | not given | 14.2867 | 13.313 | 17.9655 | 37.0893 |
| 3 | 35.1898 | 47.501 | 6.5 | not given | 24.9956 | 2.6041 | 28.6744 | 37.0893 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 212.2695 | 5 | 1.92286 / 20.88 | element 1 |
| 2 | -139.1666 | 1 | 1.59282 / 68.62 | element 2 |
| 3 | 36.1996 | 10.3366 | air |  |
| 4 | 216.2681 | 6.0443 | 1.497 / 81.61 | element 3 |
| 5 | -37.8837 | 2.2524 | air |  |
| 6 | -28.7055 | 0.8 | 1.84666 / 23.78 | element 4 |
| 7 | -50.951 | 0.2 | air |  |
| 8 | 43.9348 | 12 | 1.497 / 81.61 | element 5, asphere |
| 9 | -31.3294 | d9 | air | asphere |
| 10 | -98.0288 | 0.8 | 1.497 / 81.61 | element 6 |
| 11 | 43.4918 | d11 | air | asphere |
| 12 | infinity | 1 | air |  |
| 13 | 128.6684 | 0.8 | 1.84052 / 25.16 | element 7 |
| 14 | 34.307 | 2.7517 | air |  |
| 15 | -655.0362 | 2.7599 | 1.90043 / 37.37 | element 8 |
| 16 | -60.4366 | 2.7808 | air |  |
| 17 | 39.2806 | 5.8311 | 1.497 / 81.61 | element 9 |
| 18 | -37.3238 | d18 | air |  |
| 19 | -48.5273 | 2.2089 | 1.84666 / 23.78 | element 10 |
| 20 | -30.3491 | 0.8 | 1.497 / 81.61 | element 11 |
| 21 | 30.5832 | d21 | air |  |
| 22 | infinity | 2.5 | 1.51633 / 64.14 | cover glass |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -3.39392E-06 | -2.03399E-09 | 1.64767E-12 | -3.05491E-15 |
| 9 | 0 | 6.07741E-06 | -1.25563E-09 | 4.83644E-12 | -1.70952E-15 |
| 11 | 0 | -2.41579E-06 | -5.5893E-11 | 5.89953E-12 | -2.24425E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 91.6041 | mm | 0.366 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50.1114 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 35.1898 | mm | 0.141 | printed | lens table of Example 4 in text.md |
| m_2 | magnification | position 2 | -0.75 |  | 0.004 | printed | table 4 in text.md |
| m_3 | magnification | position 3 | -1.5 |  | 0.004 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is the printed imaging distance (object to image) minus the printed total
  length TL.
- The focal length changes because groups move when the lens is focused.
- **Misprint:** the radius of surface 2 is printed 139.1666 without a minus sign. Only with
  -139.1666 do the printed focal lengths of the first group (43.5649 mm) and of the whole lens
  follow, and the rays meet.
- The table was read by an AI from the text of the patent and traced before it was taken.

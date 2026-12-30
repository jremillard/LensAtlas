# Endoscope objective, 7 elements, 0.574 mm, f/3

- lens: US9563040B2/example-3
- source: US9563040B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.574
- f_number: 3
- half_field_deg: 73
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Wide-angle optical system and endoscope". It has
7 elements with 3 aspheric surfaces. The focal length is 0.574 mm at f/3, with a half field of 73
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 11.681544 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.515625 | 1.9343 / 18.9 |  |
| 2 | -4.91864 | 0.25 | 1.7682 / 71.8 |  |
| 3 | 0.80388 | 0.741094 | air |  |
| 4 | -3.88773 | 1.333333 | 1.5163 / 64.1 | asphere |
| 5 | 2.5754 | 0.25042 | air | asphere |
| 6 | infinity | 0.625 | 1.5163 / 64.1 | plane plate |
| 7 | infinity | 0.05 | air |  |
| 8 | infinity | 0.310778 | air | stop |
| 9 | 786.25122 | 1.015625 | 1.816 / 46.6 |  |
| 10 | -3.62923 | 0.166667 | air |  |
| 11 | 3 | 1.40625 | 1.816 / 46.6 |  |
| 12 | -2.98777 | 0.390625 | 1.9343 / 18.9 |  |
| 13 | -65.80744 | 0.477509 | air |  |
| 14 | 4.8792 | 1.32624 | 1.5163 / 64.1 |  |
| 15 | -3.58578 | 0.616667 | air | asphere |
| 16 | infinity | 0.833333 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | 0.833333 | 1.5163 / 64.1 | plane plate |
| 18 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 8.0806E-02 | -6.2208E-02 | 9.78987E-03 | 8.06216E-03 |
| 5 | 0 | -6.15673E-04 | -8.60821E-03 | 1.84745E-03 | -1.68134E-04 |
| 15 | 0 | 5.75488E-02 | 1.84501E-02 | -1.43676E-02 | 8.06216E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.574 | mm | 0.00689 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this system for looking forward (this table) and to the side through a reflecting
  prism in front of it. The front prism is described in the text only.
- The printed focal length is about 1 % shorter than that of the table. The patent calculated it at
  the e line: with the e-line indices of the same glasses it follows within 0.2 %. The index 1.9343
  of the glass with the Abbe number 18.9 is already the e-line one.
- The table was read by an AI from the text of the patent and traced before it was taken.

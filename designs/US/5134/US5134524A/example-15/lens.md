# Zoom lens, 11 elements, 1 to 5.5 mm, f/1.8 to 2.4

- lens: US5134524A/example-15
- source: US5134524A
- example: Example 15 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.5
- f_number: 1.8 to 2.4
- half_field_deg: 24.55 to 4.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 11
elements and 2 aspheric surfaces. The focal length is 1 to 5.5 mm at f/1.8 to 2.4, with a half field
of 24.55 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 24.55 | 0.13 | 1.29 | 0.85 | 0.8365078 |
| 2 | 2.47 | not given | not given | 1.86 | 0.57 | 0.66 | 1.019785 |
| 3 | 5.5 | 2.4 | 4.7 | 2.87 | 0.15 | 1.12 | 0.564574 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.019 | 0.139 | 1.80518 / 25.4 | element 1 |
| 2 | 3.562 | 0.524 | 1.51633 / 64.1 | element 2 |
| 3 | -13.507 | 0.021 | air |  |
| 4 | 3.048 | 0.353 | 1.65844 / 50.9 | element 3 |
| 5 | 12.925 | d5 | air |  |
| 6 | 6.54 | 0.085 | 1.834 / 37.2 | element 4 |
| 7 | 0.804 | 0.24 | air |  |
| 8 | -0.914 | 0.085 | 1.51823 / 59 | element 5 |
| 9 | 1.354 | 0.246 | 1.84666 / 23.9 | element 6 |
| 10 | -4.285 | d10 | air |  |
| 11 | infinity | 0.1443 | air | stop |
| 12 | 1.745 | 0.449 | 1.62299 / 58.1 | element 7, asphere |
| 13 | -1.587 | 0.061 | air |  |
| 14 | -1.301 | 0.085 | 1.80518 / 25.4 | element 8 |
| 15 | -3.268 | d15 | air |  |
| 16 | 2.49 | 0.085 | 1.84666 / 23.9 | element 9 |
| 17 | 1.418 | 0.016 | air |  |
| 18 | 1.498 | 0.46 | 1.60311 / 60.7 | element 10 |
| 19 | -2.049 | 0.535 | air | asphere |
| 20 | infinity | 0.642 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.728E-02 | -9.754E-03 | 4.633E-02 |
| 19 | 0 | 6.82E-02 | -1.088E-02 | -1.864E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 15 in text.md |
| f_2 | focal length | position 2 | 2.47 | mm | 0.00988 | printed | Example 15 in text.md |
| f_3 | focal length | position 3 | 5.5 | mm | 0.022 | printed | Example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficient C of surface 12 is printed as -9.754 x 10^-4. With 10^-3 it is of the size of the
  other examples (-1.1 x 10^-2 in Examples 13 and 14, -1.6 x 10^-2 in Example 16) and the rays at
  the edge of the beam are three times as sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Endoscope objective, 10 elements, 1.441 mm, f/3.486

- lens: US12484763B2/example-1
- source: US12484763B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.441
- f_number: 3.486
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Objective optical system, image
pickup apparatus, and endoscope". It has 10 elements and 3 aspheric surfaces. The focal length is
1.441 mm at f/3.486.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 46.5 from surface 1.
- Stop: not given in the text. The free radius is smallest, 0.6, at surfaces 6 and 7. Use surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9142 | 0.4 | 1.81093 / 40.91 | element 1, asphere |
| 2 | 1.0606 | 0.84 | air | asphere |
| 3 | -18.377 | 0.5 | 2.00912 / 29.14 | element 2 |
| 4 | 2.634 | 1.2 | 1.85504 / 23.78 | element 3 |
| 5 | -8.532 | 0.547 | air |  |
| 6 | infinity | 0.35 | 1.65425 / 58.55 | element 4, asphere |
| 7 | -35.645 | 0.72 | air |  |
| 8 | infinity | 0.4 | 2.00912 / 29.14 | element 5 |
| 9 | 9.972 | 0.78 | 1.80642 / 34.97 | element 6 |
| 10 | -3.375 | 0.08 | air |  |
| 11 | 24.688 | 0.9 | 1.73234 / 54.68 | element 7 |
| 12 | -2.782 | 0.53 | 1.93429 / 18.9 | element 8 |
| 13 | -5.625 | 0.35 | air |  |
| 14 | infinity | 0.4 | 1.47311 / 66.02 |  |
| 15 | infinity | 0.679 | air |  |
| 16 | 3.375 | 1.3 | 1.73234 / 54.68 | element 9 |
| 17 | -3.375 | 0.35 | 2.00912 / 29.14 | element 10 |
| 18 | 8.042 | 0.856 | air |  |
| 19 | infinity | 0.5 | 1.51825 / 64.14 |  |
| 20 | infinity | 0.36 | 1.507 / 63.26 |  |
| 21 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.8038 | 7.5461E-04 | 5.6034E-04 | -1.8566E-04 |
| 2 | -0.1138 | 2.5141E-03 | -7.2518E-04 | 4.5926E-03 |
| 6 | 0 | 0 | 0 | 6E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.441 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

# Magnifying endoscope objective, 11 elements, up to 2.9 times

- lens: US7511892B2/example-4
- source: US7511892B2
- example: Example 4, tables 8 and 9, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.347 to 1.704
- f_number: 5.88 to 7.87
- half_field_deg: 65.93
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Image-acquisition optical
system". It shows a normal wide-angle view, and by moving two or three groups it becomes a small
microscope that sees tissue in close contact at 2.9 times. It has 11 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.93 degrees at the weakest magnification.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d8 | d14 | d17 |
|---|---|---|---|---|---|---|
| 1 | 1.347 | 5.88 | 24 | 2.04 | 0.1 | 2.88 |
| 2 | 1.417 | 7.26 | 0.97 | 3.01 | 0.97 | 1.04 |
| 3 | 1.704 | 7.87 | 0.02 | 0.08 | 4.61 | 0.34 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.26 | 1.88814 / 40.78 | element 1 |
| 2 | 1.0783 | 0.84 | air |  |
| 3 | infinity | 0.4 | 1.51564 / 75.00 | filter plate |
| 4 | infinity | 0.3 | air |  |
| 5 | -12.9582 | 0.378 | 1.59143 / 61.14 | element 2 |
| 6 | -3.339 | 0.244 | air |  |
| 7 | -2.4574 | 0.752 | 1.59911 / 39.24 | element 3 |
| 8 | -1.8586 | d8 | air |  |
| 9 | 2.7326 | 0.16 | 1.88815 / 40.76 | element 4 |
| 10 | 1.4033 | 0.04 | air |  |
| 11 | 1.3935 | 0.628 | 1.48915 / 70.23 | element 5 |
| 12 | -1.1556 | 0.172 | 2.01169 / 28.27 | element 6 |
| 13 | -1.595 | 0.072 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -17.0817 | 0.2 | 1.48915 / 70.23 | element 7 |
| 16 | 1.2784 | 0.372 | 1.69417 / 31.07 | element 8 |
| 17 | 1.7155 | d17 | air |  |
| 18 | 6.0465 | 0.625 | 1.49846 / 81.54 | element 9 |
| 19 | -6.142 | 0.014 | air | asphere |
| 20 | 4.3161 | 0.858 | 1.49846 / 81.54 | element 10 |
| 21 | -5.0355 | 0.04 | air |  |
| 22 | 12.2602 | 0.3 | 1.93429 / 18.90 | element 11 |
| 23 | 4.4444 | 1.932 | air |  |
| 24 | infinity | 0.6 | 1.52498 / 59.89 | filter plate |
| 25 | infinity | 0.18 | air |  |
| 26 | infinity | 1 | 1.51825 / 64.14 | filter plate |
| 27 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | 1.3312E-03 | 2.30926E-03 | -1.21392E-03 | 2.68075E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.347 | mm | 0.00539 | printed | lens table of Example 4, tables 8 and 9 in text.md |
| f_2 | focal length | position 2 | 1.417 | mm | 0.00567 | printed | lens table of Example 4, tables 8 and 9 in text.md |
| f_3 | focal length | position 3 | 1.704 | mm | 0.00682 | printed | lens table of Example 4, tables 8 and 9 in text.md |
| m_1 | magnification | position 1 | -0.05 |  | 0.006 | printed | variable parameters of Example 4 in text.md |
| m_2 | magnification | position 2 | -0.71 |  | 0.00284 | printed | variable parameters of Example 4 in text.md |
| m_3 | magnification | position 3 | -2.9 |  | 0.0116 | printed | variable parameters of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space, from the cover glass to the image, has only its name in the table and no number.
  The printed magnifications and focus follow with 0 mm.
- The half field stands in table 1 of the patent, in the line ".epsilon.", a misprint for the
  .omega. of condition (5), and holds for position 1. A ray traced at this angle meets the image
  within 2 percent of the largest image height that follows from two other lines of that table.
- The table was read by an AI from the text of the patent and traced before it was taken.

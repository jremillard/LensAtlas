# Magnifying endoscope objective, 11 elements, up to 3.13 times

- lens: US7511892B2/example-5
- source: US7511892B2
- example: Example 5, tables 11 and 12, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.073 to 1.246
- f_number: 6.54 to 7.49
- half_field_deg: 28.79
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Image-acquisition optical
system". It shows a normal wide-angle view, and by moving two or three groups it becomes a small
microscope that sees tissue in close contact at 3.13 times. It has 11 elements.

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
- Half field: 28.79 degrees at the weakest magnification.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d11 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 2.073 | 6.54 | 500 | 0.08 | 0.12 | 5.04 |
| 2 | 2.187 | 7.64 | 3.74 | 0.08 | 4.96 | 0.2 |
| 3 | 1.246 | 7.49 | 0.01 | 4.92 | 0.12 | 0.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7989 | 0.33 | 1.88814 / 40.78 | element 1 |
| 2 | 0.726 | 0.568 | air | asphere |
| 3 | infinity | 0.5 | 1.51564 / 75.00 | filter plate |
| 4 | infinity | 0.337 | air |  |
| 5 | -36.0718 | 1.06 | 1.48915 / 70.23 | element 2 |
| 6 | -1.1626 | 0.269 | 1.85504 / 23.78 | element 3 |
| 7 | -1.4134 | 0.016 | air |  |
| 8 | 4.6694 | 0.955 | 1.48915 / 70.23 | element 4 |
| 9 | -1.3002 | 0.2 | 2.01169 / 28.27 | element 5 |
| 10 | -2.0147 | 0.16 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -164.6544 | 0.16 | 1.60520 / 65.44 | element 6 |
| 13 | 1.2497 | 0.648 | 1.59667 / 35.31 | element 7 |
| 14 | 4.3451 | d14 | air |  |
| 15 | 6.7639 | 0.2 | 1.56606 / 60.67 | element 8 |
| 16 | 3.8773 | d16 | air |  |
| 17 | 6.5091 | 0.852 | 1.49846 / 81.54 | element 9 |
| 18 | -5.4683 | 0.04 | air |  |
| 19 | 2.9449 | 1.34 | 1.48915 / 70.23 | element 10 |
| 20 | -4.5431 | 0.11 | air |  |
| 21 | -3.8082 | 0.327 | 1.93429 / 18.90 | element 11 |
| 22 | 9.8379 | 0.425 | air |  |
| 23 | infinity | 0.311 | 1.52498 / 59.89 | filter plate |
| 24 | infinity | 0.147 | air |  |
| 25 | infinity | 1 | 1.51825 / 64.14 | filter plate |
| 26 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.76972E-01 | 1.75754E-01 | -1.55218E+00 | 8.27607E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.073 | mm | 0.00829 | printed | lens table of Example 5, tables 11 and 12 in text.md |
| f_2 | focal length | position 2 | 2.187 | mm | 0.00875 | printed | lens table of Example 5, tables 11 and 12 in text.md |
| f_3 | focal length | position 3 | 1.246 | mm | 0.00498 | printed | lens table of Example 5, tables 11 and 12 in text.md |
| m_2 | magnification | position 2 | -0.51 |  | 0.00204 | printed | variable parameters of Example 5 in text.md |
| m_3 | magnification | position 3 | -3.13 |  | 0.0125 | printed | variable parameters of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space, from the cover glass to the image, has only its name in the table and no number.
  The printed magnifications and focus follow with 0 mm.
- The half field stands in table 1 of the patent, in the line ".epsilon.", a misprint for the
  .omega. of condition (5), and holds for position 1. A ray traced at this angle meets the image
  within 2 percent of the largest image height that follows from two other lines of that table.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Endoscope objective, 4 elements, 0.79 mm, f/5.63

- lens: US9709796B2/example-4
- source: US9709796B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.79
- f_number: 5.63
- half_field_deg: 67.3
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Fujifilm from the patent "Objective lens for endoscopes and endoscope". It
has 4 elements with 2 aspheric surfaces. The focal length is 0.79 mm at f/5.63, with a half field of
67.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic constant as K where 1+K stands in the usual formula (1 is a sphere).
  Here 1 is subtracted.

## System

- Object at a distance of 6.7 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | 1.883 / 40.95 |  |
| 2 | 0.9128 | 0.32 | air | asphere |
| 3 | infinity | 0.86 | 1.89286 / 20.36 | plane plate |
| 4 | infinity | 0.3 | air |  |
| 5 | infinity | 1.15 | 1.89286 / 20.36 | plane plate |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.035 | air | stop |
| 8 | infinity | 0.6 | 1.69895 / 30.13 |  |
| 9 | -1.7856 | 0.3 | air |  |
| 10 | 2.2913 | 0.85 | 1.497 / 81.54 | asphere |
| 11 | -0.8333 | 0.37 | 1.92286 / 18.90 |  |
| 12 | -1.4005 | 0.5285 | air |  |
| 13 | infinity | 1.05 | 1.5592 / 53.92 | plane plate |
| 14 | infinity | 1.15 | 1.5592 / 53.92 | plane plate |
| 15 | infinity | 0.15 | 1.51633 / 64.05 | plane plate |
| 16 | infinity | 0.0484 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.433099E-02 | 4.7600102E-01 | -9.5719219E-01 | 2.0261452E+00 |
| 10 | 0 | 9.4958424E-02 | 1.9887186E-01 | -5.6841522E+00 | 1.6851212E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.79 | mm | 0.00316 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

# Endoscope objective, 7 elements, 0.547 mm, f/5

- lens: US9563040B2/example-5
- source: US9563040B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.547
- f_number: 5
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Wide-angle optical system and endoscope". It has
7 elements with 3 aspheric surfaces. The focal length is 0.547 mm at f/5, with a half field of 80
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6.292165 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.294118 | 1.883 / 40.8 |  |
| 2 | 0.8479 | 0.487395 | air |  |
| 3 | infinity | 0.464607 | 1.9343 / 18.9 |  |
| 4 | -3.36303 | 0.084034 | air |  |
| 5 | -8.40336 | 0.840336 | 1.5163 / 64.1 | asphere |
| 6 | 1.22079 | 0.533938 | air | asphere |
| 7 | infinity | 0.504202 | 1.5163 / 64.1 | plane plate |
| 8 | infinity | 0.02521 | air |  |
| 9 | infinity | 0.281827 | air | stop |
| 10 | 5.09426 | 0.94958 | 1.792 / 47.4 |  |
| 11 | -5.09426 | 0.130195 | air |  |
| 12 | 2.79328 | 1.310924 | 1.7292 / 54.7 |  |
| 13 | -2.79328 | 0.327731 | 1.9343 / 18.9 |  |
| 14 | infinity | 0.084034 | air |  |
| 15 | infinity | 0.336134 | 1.5163 / 64.1 | plane plate |
| 16 | infinity | 0.084034 | air |  |
| 17 | 2.89916 | 1.159664 | 1.5163 / 64.1 |  |
| 18 | -2.43697 | 0.554439 | air | asphere |
| 19 | infinity | 0.756303 | 1.5163 / 64.1 | plane plate |
| 20 | infinity | 0.588235 | 1.5163 / 64.1 | plane plate |
| 21 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.72083E-01 | -2.1606E-01 | 9.71054E-02 | 0 |
| 6 | -5.101829 | 7.70935E-02 | -1.24607E-02 | -6.17295E-03 | 1.85243E-03 |
| 18 | 0 | 1.59629E-01 | -1.24019E-01 | 1.42429E-01 | -4.89314E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.547 | mm | 0.00656 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this system for looking forward (this table) and to the side through a reflecting
  prism in front of it. The front prism is described in the text only.
- The printed focal length is about 1 % shorter than that of the table. The patent calculated it at
  the e line: with the e-line indices of the same glasses it follows within 0.2 %. The index 1.9343
  of the glass with the Abbe number 18.9 is already the e-line one.
- The table was read by an AI from the text of the patent and traced before it was taken.

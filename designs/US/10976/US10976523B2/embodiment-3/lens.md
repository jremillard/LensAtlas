# Camera lens, 7 elements, f/1.68

- lens: US10976523B2/embodiment-3
- source: US10976523B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.68
- half_field_deg: 37.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens assembly".
It has 7 elements with 14 aspheric surfaces. The patent prints no focal length; the table gives
4.138 mm at f/1.68, with a half field of 37.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1094 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8613 | 0.5896 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.3099 | 0.1 | air | asphere |
| 3 | 12.6161 | 0.19 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.1 | 0.2188 | air | asphere |
| 5 | 2.1506 | 0.4773 | 1.55 / 56.1 | element 3, asphere |
| 6 | 10.6629 | 0.5887 | air | asphere |
| 7 | -4.7485 | 0.19 | 1.65 / 73.5 | element 4, asphere |
| 8 | -6.7801 | 0.203 | air | asphere |
| 9 | 6.7924 | 0.7024 | 1.55 / 56.1 | element 5, asphere |
| 10 | -19.2185 | 0.4429 | air | asphere |
| 11 | -4.8401 | 0.3906 | 1.65 / 23.5 | element 6, asphere |
| 12 | -5.7986 | 0.1443 | air | asphere |
| 13 | -2.8386 | 0.3216 | 1.54 / 55.7 | element 7, asphere |
| 14 | 7.6717 | 0.4458 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0658 | -7.76E-03 | 2.451E-03 | -2.496E-02 | 3.0874E-02 | -2.234E-02 | 7.254E-03 | -1.11E-03 |
| 2 | 2.2903 | 5.46E-03 | -2.778E-02 | -1.4475E-01 | 4.8689E-01 | -7.9651E-01 | 7.3033E-01 | -3.7707E-01 |
| 3 | 17.8062 | 1.52E-03 | -4.355E-02 | -3.25E-02 | 3.0441E-01 | -6.1437E-01 | 6.3225E-01 | -3.5838E-01 |
| 4 | -11.5083 | -3.302E-02 | 2.615E-02 | -1.5476E-01 | 6.4264E-01 | -1.3279E+00 | 1.5763E+00 | -1.0897E+00 |
| 5 | -1.1057 | -5.053E-02 | -4.19E-03 | 4.5308E-02 | -1.8785E-01 | 3.7403E-01 | -4.4317E-01 | 3.1409E-01 |
| 6 | 61.891 | -2.99E-02 | -4.279E-02 | 7.0292E-02 | -2.0173E-01 | 3.5668E-01 | -3.9277E-01 | 2.6684E-01 |
| 7 | 5.2157 | -1.095E-02 | -3.3811E-01 | 1.0574E+00 | -1.8076E+00 | 2.0647E+00 | -1.4689E+00 | 5.7127E-01 |
| 8 | 8.8851 | 3.5555E-02 | -4.7437E-01 | 1.2357E+00 | -1.8067E+00 | 1.8091E+00 | -1.1697E+00 | 4.4414E-01 |
| 9 | -13.5545 | 6.2099E-02 | -2.417E-01 | 2.9867E-01 | -2.0539E-01 | 2.4229E-02 | 8.9325E-02 | -8.109E-02 |
| 10 | 38.4079 | 1.0064E-01 | -9.352E-02 | 4.2414E-02 | -8.59E-03 | -1.56E-03 | 1.274E-03 | -2.6E-04 |
| 11 | 1.1809 | -5.606E-02 | 1.1662E-01 | -2.1005E-01 | 2.1234E-01 | -1.2775E-01 | 4.7065E-02 | -1.038E-02 |
| 12 | -0.7146 | -1.7881E-01 | 4.8305E-01 | -6.4967E-01 | 4.7243E-01 | -2.0583E-01 | 5.57E-02 | -9.2E-03 |
| 13 | 0.0473 | -1.1088E-01 | 4.8083E-01 | -7.3168E-01 | 5.5857E-01 | -2.4609E-01 | 6.5687E-02 | -1.051E-02 |
| 14 | -99 | 7.4725E-02 | -6.355E-02 | -1.83E-03 | 1.7444E-02 | -8.28E-03 | 1.917E-03 | -2.5E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.59E-04 | -2.6E-05 |
| 2 | 1.0284E-01 | -1.157E-02 |
| 3 | 1.0676E-01 | -1.309E-02 |
| 4 | 4.0679E-01 | -6.319E-02 |
| 5 | -1.2291E-01 | 2.0656E-02 |
| 6 | -1.0315E-01 | 1.7393E-02 |
| 7 | -9.303E-02 | -3E-05 |
| 8 | -8.71E-02 | 6.436E-03 |
| 9 | 3.0427E-02 | -4.43E-03 |
| 10 | 1.72E-05 | 0 |
| 11 | 1.256E-03 | -6.4E-05 |
| 12 | 8.5E-04 | -3.4E-05 |
| 13 | 9.28E-04 | -3.5E-05 |
| 14 | 1.75E-05 | -5.2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.4458 | mm | 0.083 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.138 mm follows from the table.
- The F-number was added in the second check from the text of the patent. The F-number is f/EPD in
  the table of conditions.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 1 to 14 were missing or had been read wrongly.

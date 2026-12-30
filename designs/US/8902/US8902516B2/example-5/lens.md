# Camera lens, 6 elements, 1.32 mm, f/2.0

- lens: US8902516B2/example-5
- source: US8902516B2
- example: Example 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.32
- f_number: 2.0
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 1.32 mm at f/2.0.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table. The text says that the full field of all examples is about 187
  to 213 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.2309 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 4.2655 | 2.36488 | air |  |
| 3 | -14.3608 | 1.04 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.8967 | 1.14456 | air | asphere |
| 5 | 3.3658 | 2.7 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 9.4707 | 0.35592 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 6.5456 | 2.65 | 1.755 / 52.3 | element 4 |
| 9 | -3.1926 | 0.2 | air |  |
| 10 | -4.3364 | 0.8 | 1.9229 / 18.9 | element 5 |
| 11 | infinity | 0.15 | air |  |
| 12 | 5.6339 | 2.55868 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.3389 | 2 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.54266 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 3.7811555E-02 | -1.6160127E-03 | -1.4095377E-03 | -3.022191E-04 | -3.0735246E-05 | 4.1828658E-06 | 3.2034393E-06 |
| 4 | -1.0 | 7.4931771E-02 | -3.1633167E-02 | 2.3119481E-02 | 1.0008256E-02 | 4.0057849E-04 | -1.175356E-03 | -7.1891984E-04 |
| 5 | -1.0 | -5.1131479E-03 | 2.2074704E-02 | 3.0719775E-03 | 1.8526233E-03 | 4.5609354E-04 | -3.6753804E-04 | -2.7270189E-04 |
| 6 | -1.0 | -8.9411174E-04 | 1.9405032E-02 | 1.0981925E-02 | -1.7212328E-02 | 1.3724146E-02 | 1.9615554E-02 | -2.3819658E-03 |
| 12 | -1.0 | 4.3154744E-03 | -7.0669105E-03 | 6.1739432E-04 | 4.9263058E-04 | 1.0668437E-04 | 1.1207469E-05 | -2.9527996E-07 |
| 13 | -1.0 | -1.4811408E-05 | 1.5681532E-02 | -1.7239449E-03 | -7.9108696E-04 | 1.186622E-05 | 9.5240445E-05 | 3.518562E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.0786706E-06 | 2.498509E-07 | 3.3807961E-08 | -4.7299349E-09 | -4.493693E-09 | -1.7003329E-09 | -3.8849878E-10 |
| 4 | -2.9310423E-04 | -8.6296934E-05 | -1.2451591E-06 | 5.8162544E-06 | 6.240799E-06 | 3.2559166E-06 | 1.1256385E-06 |
| 5 | -3.6915445E-05 | 4.7574047E-05 | 3.1912358E-05 | 8.4495446E-06 | -2.0043911E-06 | -3.4761417E-06 | -2.0322497E-06 |
| 6 | -2.0798381E-02 | -1.7378631E-02 | 1.4245183E-02 | -1.7196294E-02 | 8.4967937E-02 | -7.2935404E-02 | -3.3625789E-02 |
| 12 | -4.198021E-07 | -2.5621751E-07 | -1.9072134E-07 | -1.5462652E-07 | -7.2535581E-08 | -1.9075035E-08 | 2.8798823E-09 |
| 13 | 6.7433629E-06 | -1.3068711E-06 | -1.3247424E-06 | -4.6145349E-07 | -2.6256064E-09 | 8.0100644E-08 | 6.3718843E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -2.6709783E-11 | 3.497298E-11 | 7.1825777E-12 | -6.1501468E-13 |
| 4 | 1.3622319E-07 | -1.2526405E-07 | -9.4629348E-08 | 2.1467086E-08 |
| 5 | -4.9246045E-07 | 1.4161194E-07 | 2.2618228E-07 | -2.8477257E-08 |
| 6 | 1.201224E-01 | -1.1045902E-01 | 4.0359007E-02 | -3.4225506E-03 |
| 12 | 7.5834395E-09 | 3.8142324E-09 | -4.2353527E-10 | -4.5096091E-10 |
| 13 | -2.2748883E-08 | 9.5194244E-09 | -5.925207E-09 | 8.8948423E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.32 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.46 | mm | 0.0597 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.07 | mm | 0.0246 | printed | lens table of Example 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.7 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.7 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A14 of surface 6 is 8.4967937E-02, the patent text has 8.4967937E-03. The
  sister examples have this power of ten, and the picture away from the axis is sharper with it.
- The F-number 2.0 is the one the text gives for all examples.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

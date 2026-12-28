# Camera lens, 14 elements, 6.29 mm, f/2.07

- lens: US9575295B2/example-3
- source: US9575295B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.29
- f_number: 2.07
- half_field_deg: 42.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 10 aspheric surfaces. The focal length is 6.29 mm at f/2.07, with a half field of 42.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.5764 | 1.11 | 2.001 / 29.13 | element 1 |
| 2 | 29.8477 | 6.0998 | 1.59282 / 68.63 | element 2 |
| 3 | 265.6706 | 0.1 | air |  |
| 4 | 31.0261 | 4.3998 | 1.741 / 52.64 | element 3 |
| 5 | 119.0518 | 0.3999 | air |  |
| 6 | 67.5406 | 0.7 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 6.4253 | 5 | air | asphere |
| 8 | -18.0321 | 0.7 | 1.881 / 40.14 | element 5 |
| 9 | -805.2441 | 0.0998 | air |  |
| 10 | 27.9092 | 1.9998 | 1.95906 / 17.47 | element 6 |
| 11 | -72.886 | 18.2731 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | 9.3398 | 3.3674 | 1.68893 / 31.08 | element 7, asphere |
| 14 | -178.2638 | 0.1 | air | asphere |
| 15 | 21.3301 | 1.9345 | 1.48749 / 70.23 | element 8 |
| 16 | -150.8359 | 0.5 | 2.00272 / 19.32 | element 9 |
| 17 | 11.9134 | 1.4567 | air |  |
| 18 | -25.1753 | 0.7998 | 1.82115 / 24.06 | element 10, asphere |
| 19 | -25.9402 | 0.9408 | air | asphere |
| 20 | 14.0849 | 3.4998 | 1.497 / 81.54 | element 11 |
| 21 | -8.968 | 2.6233 | air |  |
| 22 | 227.1045 | 2.0245 | 1.58144 / 40.75 | element 12 |
| 23 | -15.9739 | 0.9158 | air |  |
| 24 | -6.9273 | 0.8002 | 1.8208 / 42.71 | element 13, asphere |
| 25 | 30.1395 | 2.4328 | air | asphere |
| 26 | 16.3724 | 2.7998 | 1.80139 / 45.45 | element 14, asphere |
| 27 | -44.1077 | 2 | air | asphere |
| 28 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.103 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -9.916709E-04 | 9.3280616E-04 | -4.5723611E-04 | 1.2507602E-04 | -1.7269109E-05 | 1.5374225E-07 | 3.2555257E-07 |
| 7 | -0.16555804 | -1.3480335E-03 | 1.4364831E-03 | -9.2313695E-04 | 3.4847185E-04 | -7.3592517E-05 | 4.3994024E-06 | 1.7526768E-06 |
| 13 | 0 | 4.3958871E-05 | -2.122451E-04 | 6.8837255E-05 | -2.3673332E-06 | -6.9846258E-06 | 1.9070601E-06 | 2.5580785E-08 |
| 14 | 0 | -2.4466894E-04 | -3.8461484E-05 | -6.6248027E-05 | 2.7829108E-05 | 8.0462252E-07 | -2.2180496E-06 | 1.8874099E-07 |
| 18 | 0 | -5.0073289E-03 | 7.7945414E-03 | -8.2990967E-03 | 4.8007518E-03 | -1.5033298E-03 | 1.8373037E-04 | 3.5687736E-05 |
| 19 | 0 | -3.515188E-03 | 5.9261717E-03 | -5.8298756E-03 | 2.9801767E-03 | -6.9583571E-04 | -1.8981992E-05 | 5.2204106E-05 |
| 24 | 0 | 4.2586962E-03 | -7.116342E-04 | 7.7776986E-04 | -1.2412874E-03 | 8.3133933E-04 | -2.8002315E-04 | 4.1424575E-05 |
| 25 | 0 | 2.3995755E-03 | 2.0606475E-03 | -2.5213953E-03 | 1.1017848E-03 | -1.3774859E-04 | -7.0999219E-05 | 3.1709933E-05 |
| 26 | 0 | -8.2511069E-03 | 1.1547781E-02 | -7.275604E-03 | 2.3858111E-03 | -3.3768387E-04 | -2.5407632E-05 | 1.6682819E-05 |
| 27 | 0 | -1.0417735E-02 | 1.5969045E-02 | -1.0830465E-02 | 4.0257026E-03 | -7.9287309E-04 | 4.3703935E-05 | 1.4369911E-05 |

| surface | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|
| 6 | -4.3554048E-08 | 8.1189763E-10 | 2.8872573E-10 | -2.6242433E-11 | 7.2104461E-13 |
| 7 | -4.3967308E-07 | 2.4685955E-08 | 4.2501909E-09 | -7.0474379E-10 | 3.0421509E-11 |
| 13 | -8.1311435E-08 | 7.0165009E-09 | 1.0586819E-09 | -1.4259749E-10 | 0 |
| 14 | 5.75765E-08 | -7.052218E-09 | -5.7046659E-10 | 7.9527099E-11 | 0 |
| 18 | -1.7268535E-05 | 2.4581726E-06 | -4.469551E-08 | -2.4477291E-08 | 1.9797804E-09 |
| 19 | -1.0988799E-05 | 6.7840717E-08 | 3.2245967E-07 | -5.1593382E-08 | 2.7203862E-09 |
| 24 | 2.2868768E-06 | -1.8766225E-06 | 2.757925E-07 | -1.4281623E-08 | 0 |
| 25 | -3.0027412E-06 | -8.2245675E-07 | 2.2132827E-07 | -1.5397021E-08 | 0 |
| 26 | -2.0333986E-06 | -4.3651605E-08 | 3.3007801E-08 | -2.9847525E-09 | 8.9844608E-11 |
| 27 | -3.1218516E-06 | 1.4906546E-07 | 2.2076846E-08 | -3.130937E-09 | 1.173569E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.29 | mm | 0.0252 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.

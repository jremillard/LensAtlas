# Camera lens, 7 elements, 6.85 mm, f/1.87

- lens: US9606338B2/example-4
- source: US9606338B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.85
- f_number: 1.87
- half_field_deg: 44.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 6.85 mm at f/1.87, with a half field of 44.02
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.8085 | 0.5 | 1.851348 / 40.1 | element 1, asphere |
| 2 | 8.0009 | 3.1 | air | asphere |
| 3 | 18.1865 | 2.2 | 2.001784 / 19.32 | element 2, asphere |
| 4 | 63.6176 | 18.22 | air | asphere |
| 5 | infinity | 1.1 | air | stop |
| 6 | 9.4122 | 3.4 | 1.743198 / 49.29 | element 3, asphere |
| 7 | 11387.2258 | 0.1 | air | asphere |
| 8 | 12.3174 | 2.41 | 1.592824 / 68.63 | element 4 |
| 9 | -39.7097 | 0.5 | 1.72825 / 28.46 | element 5 |
| 10 | 6.6847 | 1.4 | air |  |
| 11 | 2057.2276 | 1.75 | 1.496999 / 81.54 | element 6 |
| 12 | -16.4293 | 6.31 | air |  |
| 13 | 29.8603 | 2.6 | 1.568672 / 58.5 | element 7, asphere |
| 14 | -29.973 | 5.85 | air |  |
| 15 | infinity | 1.12 | 1.516798 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.927007 | 1.509239E-03 | -7.356746E-04 | 4.062201E-04 | -1.411571E-04 | 2.624348E-05 | -3.672883E-06 | 7.842565E-07 |
| 2 | -0.7530931 | 1.488012E-03 | -7.118205E-04 | 7.165524E-06 | 2.839503E-04 | -2.062516E-04 | 7.045235E-05 | -1.275304E-05 |
| 3 | -0.0007523 | -2.747292E-04 | -4.403335E-05 | -5.069562E-07 | 5.311323E-07 | 9.360437E-08 | 1.003977E-08 | 7.062747E-10 |
| 4 | 0.442964 | -2.020537E-04 | -5.486211E-05 | -3.210472E-07 | 5.578752E-07 | 5.302013E-08 | 2.13725E-09 | -2.292639E-11 |
| 6 | 0.174528 | -6.240173E-04 | 1.23688E-03 | -1.512441E-03 | 9.303736E-04 | -2.559829E-04 | -1.528658E-05 | 2.727137E-05 |
| 7 | -0.5099203 | -6.218243E-04 | 1.043096E-03 | -7.83367E-04 | 3.421226E-04 | -2.859463E-05 | -3.658623E-05 | 1.379183E-05 |
| 13 | 0.187491 | -2.041829E-04 | -7.773821E-06 | -6.556539E-05 | 7.035792E-05 | -3.111186E-05 | 6.715318E-06 | -8.456706E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -1.248418E-07 | 6.882005E-09 | -5.566142E-10 | 1.714668E-10 | 5.787833E-12 | -4.787497E-12 | 3.582814E-13 |
| 2 | 1.045513E-06 | -4.530782E-08 | 3.227449E-08 | -8.579144E-09 | 3.813212E-10 | 5.597657E-11 | 1.663652E-11 |
| 3 | 1.172356E-11 | -6.857607E-12 | -1.518137E-12 | -2.274518E-13 | -2.704657E-14 | -2.576184E-15 | -1.754908E-16 |
| 4 | -5.399106E-12 | 4.664736E-13 | 8.168838E-14 | -2.849101E-14 | -1.384507E-14 | -3.493086E-15 | -6.509657E-16 |
| 6 | -4.451831E-06 | -6.790587E-07 | 1.949455E-07 | 2.206322E-08 | -6.75973E-09 | -7.614185E-10 | 2.09532E-10 |
| 7 | -4.395265E-07 | -7.14901E-07 | 1.512834E-07 | -1.745399E-09 | -5.085221E-09 | 1.328121E-09 | -1.578971E-10 |
| 13 | 1.153011E-07 | -1.324672E-08 | -3.263999E-09 | 1.850598E-09 | -3.320138E-10 | 3.409223E-12 | 6.643974E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -2.863674E-14 | 7.362392E-15 | -7.440402E-16 | 2.398074E-17 |
| 2 | -5.406193E-12 | 3.988789E-13 | 2.323181E-15 | -8.861798E-16 |
| 3 | 3.860837E-19 | 2.352825E-18 | 4.500161E-19 | 3.991574E-20 |
| 4 | -9.112883E-17 | -8.411602E-18 | 3.860295E-19 | 4.274764E-19 |
| 6 | 2.583756E-11 | -9.982828E-12 | 9.472527E-13 | -3.055897E-14 |
| 7 | 1.091087E-11 | -2.546611E-12 | 4.98907E-13 | -3.048432E-14 |
| 13 | -4.040676E-13 | -1.019088E-13 | 1.410185E-14 | -4.919701E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.85 | mm | 0.0274 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

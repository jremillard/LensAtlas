# Miniature camera lens, 5 elements, 4.142 mm, f/2.2

- lens: US9664880B2/example-5
- source: US9664880B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.142
- f_number: 2.2
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.142
mm at f/2.2, with a half field of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.209 | air | stop |
| 2 | 1.51076 | 0.729 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -8.72375 | 0.047 | air | asphere |
| 4 | -90.15044 | 0.274 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.44168 | 0.471 | air | asphere |
| 6 | 56.2963 | 0.276 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 61.88797 | 0.299 | air | asphere |
| 8 | -2.40715 | 0.684 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.21226 | 0.29 | air | asphere |
| 10 | 1.84532 | 0.304 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 0.89212 | 0.543 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.592 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2239382 | 1.476936E-01 | -3.4379181E+00 | 3.4844638E+01 | -2.2375318E+02 | 9.8629164E+02 | -3.0962065E+03 | 7.0768253E+03 |
| 3 | -31.969633 | -6.7577039E-02 | 6.750698E-01 | -3.6020845E+00 | 9.4740134E+00 | -9.2589343E+00 | -5.0411911E+00 | 1.3297308E+01 |
| 4 | -342923.85 | -1.7388224E-01 | 8.8288068E-02 | 9.8899174E+00 | -9.0197588E+01 | 4.4146033E+02 | -1.4138485E+03 | 3.2058297E+03 |
| 5 | 1.1456799 | -1.2960163E-01 | 7.1198457E-01 | -1.8572461E+00 | 7.064637E-01 | 7.9337903E+00 | -1.5562453E+01 | 7.1280284E+00 |
| 6 | -1061301.4 | 1.9854411E-01 | -3.0223567E+00 | 8.3961387E+00 | -7.8935126E+00 | -8.7602091E+00 | 2.2644967E+01 | -6.9200314E+00 |
| 7 | 3091.5776 | -5.6113096E-01 | 3.9306516E+00 | -2.5968409E+01 | 1.1919409E+02 | -3.9338151E+02 | 9.4998866E+02 | -1.6905292E+03 |
| 8 | -8.7293059 | -1.9665706E-01 | 1.1370518E+00 | -7.5575293E+00 | 3.1986331E+01 | -9.3136818E+01 | 1.9616538E+02 | -3.044485E+02 |
| 9 | -3.3554556 | -2.5547863E-01 | -1.2693155E-01 | 4.2262628E+00 | -1.8538962E+01 | 4.8239087E+01 | -8.7546986E+01 | 1.1651632E+02 |
| 10 | -30.705313 | -7.9044513E-02 | -9.4923916E-01 | 3.4406599E+00 | -7.9821831E+00 | 1.4357322E+01 | -1.9322349E+01 | 1.8942832E+01 |
| 11 | -3.5571129 | -7.8505632E-01 | 1.543473E+00 | -2.1612642E+00 | 3.2743071E+00 | -4.9864005E+00 | 6.0676893E+00 | -5.3968044E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -1.1895545E+04 | 1.4623955E+04 | -1.2810692E+04 | 7.5619701E+03 | -2.686967E+03 | 4.3251558E+02 |
| 3 | -3.1052457E+00 | 1.4110914E+01 | -5.4343236E+01 | 6.1815669E+01 | -2.7949133E+01 | 3.9630793E+00 |
| 4 | -5.3236621E+03 | 6.4839431E+03 | -5.6366232E+03 | 3.2959257E+03 | -1.1547508E+03 | 1.8217753E+02 |
| 5 | 6.8729246E-01 | 1.1653908E+01 | -1.5189378E+01 | -2.7482032E+00 | 9.8968019E+00 | -3.063261E+00 |
| 6 | -9.0517575E+00 | -1.2091116E+01 | 3.3453199E+01 | -2.0927251E+01 | 3.3932247E+00 | 3.4684385E-01 |
| 7 | 2.2101219E+03 | -2.0922955E+03 | 1.3922632E+03 | -6.1626292E+02 | 1.628202E+02 | -1.9481086E+01 |
| 8 | 3.4848844E+02 | -2.9106109E+02 | 1.7326064E+02 | -7.0007964E+01 | 1.7265353E+01 | -1.9625134E+00 |
| 9 | -1.1462411E+02 | 8.2164319E+01 | -4.1540747E+01 | 1.3969325E+01 | -2.7888914E+00 | 2.4838195E-01 |
| 10 | -1.3378658E+01 | 6.7106078E+00 | -2.3250357E+00 | 5.2826891E-01 | -7.0915966E-02 | 4.2837399E-03 |
| 11 | 3.4439035E+00 | -1.5622284E+00 | 4.9289457E-01 | -1.0300595E-01 | 1.2828788E-02 | -7.2040756E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.142 | mm | 0.0166 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.424 | mm | 0.0194 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.748 | mm | 0.03 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 965.064 | mm | 7.72 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.729 | mm | 0.0298 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.571 | mm | 0.0286 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.327 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

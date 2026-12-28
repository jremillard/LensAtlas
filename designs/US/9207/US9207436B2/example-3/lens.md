# Miniature camera lens, 5 elements, 3.963 mm, f/2.4

- lens: US9207436B2/example-3
- source: US9207436B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.963
- f_number: 2.4
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.963
mm at f/2.4, with a half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.204 | air | stop |
| 2 | 1.48458 | 0.677 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 13 | 0.047 | air | asphere |
| 4 | 28.16279 | 0.283 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.72167 | 0.47 | air | asphere |
| 6 | -36.43504 | 0.287 | 1.61399 / 25.48 | element 3, asphere |
| 7 | 19.38948 | 0.303 | air | asphere |
| 8 | -3.01787 | 0.703 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.86403 | 0.273 | air | asphere |
| 10 | -6.32147 | 0.364 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.3319 | 0.557 | air | asphere |
| 12 | infinity | 0.308 | 1.567 / 37.8 |  |
| 13 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.17782156 | -6.8826849E-02 | 6.977929E-01 | -4.9058778E+00 | 3.3755222E+01 | -1.9351474E+02 | 8.2142906E+02 | -2.5139133E+03 |
| 3 | -1949.072 | -1.3390929E-01 | 6.3294741E-01 | -1.1298092E+00 | -1.1794903E+00 | 7.923111E+00 | -9.0747092E+00 | -4.1428303E+00 |
| 4 | -52.04113 | -5.1923298E-02 | 7.8505267E-02 | -2.2137331E-01 | 8.6571778E+00 | -7.725898E+01 | 3.6874646E+02 | -1.1488111E+03 |
| 5 | -0.84056209 | 5.0244951E-02 | -4.4433446E-01 | 2.0482621E+00 | -4.1722364E+00 | 1.7817881E+00 | 8.2829414E+00 | -1.36973E+01 |
| 6 | -11555680 | -1.0243281E-01 | 6.0759897E-01 | -3.5504299E+00 | 6.6641721E+00 | -2.6939549E+00 | -1.1826965E+01 | 1.9245515E+01 |
| 7 | 14.260374 | 1.4840789E-02 | -5.2709696E-01 | 3.5555155E+00 | -2.3090905E+01 | 1.0249533E+02 | -3.2829496E+02 | 7.7189684E+02 |
| 8 | -0.47247771 | -6.5461871E-02 | 1.3377813E-01 | 5.5904033E-01 | -6.2412366E+00 | 2.7327201E+01 | -7.77069E+01 | 1.5925998E+02 |
| 9 | -1.21926555 | 6.8567718E-03 | 2.8567717E-01 | -7.1405371E-01 | 3.9352317E+00 | -1.5808178E+01 | 4.0201332E+01 | -7.1161338E+01 |
| 10 | -2.8794301 | -1.0327202E-01 | 4.032637E-01 | -1.1400402E+00 | 2.981563E+00 | -6.7855706E+00 | 1.1977572E+01 | -1.5694399E+01 |
| 11 | -1.0066138407 | 1.2967763E-02 | -8.6409839E-01 | 1.5063932E+00 | -1.9509647E+00 | 2.8088172E+00 | -4.1551012E+00 | 4.9292956E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 5.6019846E+03 | -9.1746707E+03 | 1.0988746E+04 | -9.379504E+03 | 5.3948375E+03 | -1.8678209E+03 | 2.9296085E+02 |
| 3 | 1.1134401E+01 | -1.6092018E+00 | 1.0423502E+01 | -4.0365076E+01 | 4.3992727E+01 | -1.928817E+01 | 2.737421E+00 |
| 4 | 2.5367431E+03 | -4.106119E+03 | 4.8733704E+03 | -4.1258346E+03 | 2.3500222E+03 | -8.0310561E+02 | 1.2379759E+02 |
| 5 | 4.4091365E+00 | 1.2947379E-02 | 1.1384749E+01 | -1.227941E+01 | -3.7066537E+00 | 1.0250071E+01 | -3.8604308E+00 |
| 6 | -4.6267131E+00 | -7.5529588E+00 | -6.9993274E+00 | 2.2442555E+01 | -1.5616885E+01 | 3.5672499E+00 | 3.7025774E-02 |
| 7 | -1.3383421E+03 | 1.7046279E+03 | -1.5721433E+03 | 1.0193762E+03 | -4.3976658E+02 | 1.1314538E+02 | -1.3119108E+01 |
| 8 | -2.4088768E+02 | 2.6873205E+02 | -2.186672E+02 | 1.2681453E+02 | -4.9961128E+01 | 1.2028806E+01 | -1.3351231E+00 |
| 9 | 9.2219078E+01 | -8.8379875E+01 | 6.1746715E+01 | -3.042062E+01 | 9.9672582E+00 | -1.9426341E+00 | 1.7001383E-01 |
| 10 | 1.4992106E+01 | -1.0320217E+01 | 5.0434958E+00 | -1.7026099E+00 | 3.7684323E-01 | -4.9146421E-02 | 2.8610189E-03 |
| 11 | -4.271718E+00 | 2.6559612E+00 | -1.1739888E+00 | 3.609112E-01 | -7.3490473E-02 | 8.917183E-03 | -4.8731532E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.963 | mm | 0.0159 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.013 | mm | 0.0241 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.799 | mm | 0.0544 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.57 | mm | 0.165 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.992 | mm | 0.0159 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.985 | mm | 0.0159 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.268 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

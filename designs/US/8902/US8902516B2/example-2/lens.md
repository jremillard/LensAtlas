# Camera lens, 6 elements, 1.35 mm, f/2.0

- lens: US8902516B2/example-2
- source: US8902516B2
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.35
- f_number: 2.0
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 1.35 mm at f/2.0.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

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
| 1 | 18.9561 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 4.3867 | 2.28987 | air |  |
| 3 | -12.3083 | 1.04 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.9729 | 1.16578 | air | asphere |
| 5 | 3.313 | 2.7 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 10.4808 | 0.30827 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 6.5165 | 2.65028 | 1.755 / 52.3 | element 4 |
| 9 | -3.1039 | 0.2 | air |  |
| 10 | -4.1171 | 0.8 | 1.9229 / 18.9 | element 5 |
| 11 | infinity | 0.15 | air |  |
| 12 | 5.9265 | 2.13612 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.3234 | 2 | air | asphere |
| 14 | infinity | 0.55 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.37984 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 4.0338046E-02 | -1.0743021E-03 | -1.3340914E-03 | -3.0300139E-04 | -3.5147716E-05 | 2.3942538E-06 | 2.6923338E-06 |
| 4 | -1.0 | 8.2006053E-02 | -3.0966821E-02 | 2.2600377E-02 | 9.7052044E-03 | 2.8607614E-04 | -1.2051468E-03 | -7.2016083E-04 |
| 5 | -1.0 | -4.1031457E-04 | 1.8655539E-02 | 2.3662765E-03 | 1.8452264E-03 | 5.6034979E-04 | -3.0563804E-04 | -2.5133363E-04 |
| 6 | -1.0 | -8.4164986E-04 | 1.9303764E-02 | 8.3087206E-03 | -1.515956E-02 | 1.4903042E-02 | 1.8619237E-02 | -4.0107532E-03 |
| 12 | -1.0 | 2.7056963E-03 | -8.3331435E-03 | 3.5915384E-04 | 4.903799E-04 | 1.2396396E-04 | 1.8357634E-05 | 1.3536371E-06 |
| 13 | -1.0 | -3.7165884E-03 | 1.4720134E-02 | -1.6720482E-03 | -7.6194511E-04 | 8.0443566E-06 | 9.0020119E-05 | 3.3078743E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 9.6321333E-07 | 2.3044629E-07 | 3.3222817E-08 | -3.7445771E-09 | -3.9352154E-09 | -1.4883284E-09 | -3.2778828E-10 |
| 4 | -2.8843184E-04 | -8.2443878E-05 | -1.0291323E-05 | 6.7878911E-06 | 6.6186647E-06 | 3.3789865E-06 | 1.1545893E-06 |
| 5 | -3.4860208E-05 | 4.4771475E-05 | 2.9191842E-05 | 6.9740336E-06 | -2.4342311E-06 | -3.4355531E-06 | -1.3795784E-06 |
| 6 | -2.1523904E-02 | -1.6916637E-02 | 1.522042E-02 | -1.5867659E-02 | 8.5456845E-02 | -7.3423461E-02 | -3.4403288E-02 |
| 12 | -2.9365113E-07 | -3.372578E-07 | -2.3199793E-07 | -1.5993614E-07 | -6.7321062E-09 | -1.4274329E-08 | 5.2956273E-09 |
| 13 | 6.2839651E-06 | -1.3033089E-06 | -1.2571666E-06 | -4.1616396E-07 | -4.9188042E-09 | 8.8011678E-08 | 6.6092828E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.7169096E-11 | 3.4964233E-11 | 6.7873782E-12 | -1.2105185E-12 |
| 4 | 1.3587984E-07 | -1.3175931E-07 | -9.9572847E-08 | 1.4561404E-08 |
| 5 | -3.9305727E-07 | 1.9372832E-07 | 2.3498032E-07 | -4.5838906E-08 |
| 6 | 1.2048389E-01 | -1.1096351E-01 | 4.0239417E-02 | -3.177188E-03 |
| 12 | 8.3771209E-09 | 3.9001134E-09 | -5.1492254E-10 | -6.072291E-10 |
| 13 | -2.3077283E-08 | 9.4788573E-09 | -6.047012E-09 | 7.9923495E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.35 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.64 | mm | 0.0611 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.11 | mm | 0.0249 | printed | lens table of Example 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.46 | mm | 0.0357 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A7 of surface 3 is -3.5147716E-05, the patent text has -3.5147716E-06. The
  sister examples have this power of ten, and the picture away from the axis is sharper with it.
- The F-number 2.0 is the one the text gives for all examples.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

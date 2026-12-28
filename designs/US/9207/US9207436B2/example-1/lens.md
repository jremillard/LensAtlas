# Miniature camera lens, 5 elements, 4.05 mm, f/2.4

- lens: US9207436B2/example-1
- source: US9207436B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 2.4
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.05 mm
at f/2.4, with a half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.204 | air | stop |
| 2 | 1.49799 | 0.663 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 63.53558 | 0.047 | air | asphere |
| 4 | 39.00176 | 0.281 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.24397 | 0.468 | air | asphere |
| 6 | -31.71842 | 0.281 | 1.61399 / 25.48 | element 3, asphere |
| 7 | 16.94688 | 0.308 | air | asphere |
| 8 | -2.99111 | 0.709 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.86229 | 0.273 | air | asphere |
| 10 | -6.14778 | 0.338 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.36372 | 0.557 | air | asphere |
| 12 | infinity | 0.308 | 1.567 / 37.8 |  |
| 13 | infinity | 0.586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.17136755 | -6.7581677E-02 | 6.9832513E-01 | -4.9058974E+00 | 3.3754755E+01 | -1.9351551E+02 | 8.2142811E+02 | -2.5139143E+03 |
| 3 | -2012.6479 | -1.3596379E-01 | 6.3159193E-01 | -1.13041E+00 | -1.1794215E+00 | 7.9236802E+00 | -9.073795E+00 | -4.141707E+00 |
| 4 | -34.82566 | -4.9588064E-02 | 8.0195692E-02 | -2.2044635E-01 | 8.6573499E+00 | -7.7269417E+01 | 3.6874555E+02 | -1.1488123E+03 |
| 5 | -0.85749983 | 4.5587219E-02 | -4.4856831E-01 | 2.0451999E+00 | -4.1737346E+00 | 1.7820187E+00 | 8.2849359E+00 | -1.3693672E+01 |
| 6 | -8544063.9 | -9.798841E-02 | 6.0993707E-01 | -3.5492764E+00 | 6.6643543E+00 | -2.694857E+00 | -1.1826905E+01 | 1.9246918E+01 |
| 7 | 17.384281 | 1.2797804E-02 | -5.2730745E-01 | 3.5561448E+00 | -2.3089785E+01 | 1.0249622E+02 | -3.2829445E+02 | 7.7189714E+02 |
| 8 | -0.47290267 | -6.4274719E-02 | 1.3337898E-01 | 5.5843763E-01 | -6.2415051E+00 | 2.7327163E+01 | -7.7706869E+01 | 1.5926002E+02 |
| 9 | -1.22232234 | 6.0913229E-03 | 2.8679653E-01 | -7.1300486E-01 | 3.9356918E+00 | -1.5808E+01 | 4.0201415E+01 | -7.1161291E+01 |
| 10 | -2.9016179 | -1.0297422E-01 | 4.028633E-01 | -1.1402281E+00 | 2.981489E+00 | -6.7856001E+00 | 1.197756E+01 | -1.5694404E+01 |
| 11 | -1.0060884334 | 1.0962631E-02 | -8.642308E-01 | 1.5063886E+00 | -1.9509549E+00 | 2.8088238E+00 | -4.1550984E+00 | 4.9292965E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 5.6019836E+03 | -9.1746715E+03 | 1.0988746E+04 | -9.3795043E+03 | 5.3948376E+03 | -1.8678202E+03 | 2.9296228E+02 |
| 3 | 1.1135568E+01 | -1.6081787E+00 | 1.0424162E+01 | -4.0365013E+01 | 4.3992134E+01 | -1.928933E+01 | 2.7360196E+00 |
| 4 | 2.5367418E+03 | -4.1061202E+03 | 4.8733697E+03 | -4.1258346E+03 | 2.3500231E+03 | -8.0310403E+02 | 1.2379954E+02 |
| 5 | 4.4138082E+00 | 1.7603356E-02 | 1.1388246E+01 | -1.2277834E+01 | -3.7072287E+00 | 1.0247387E+01 | -3.8648786E+00 |
| 6 | -4.6215513E+00 | -7.5445912E+00 | -6.9891228E+00 | 2.2453523E+01 | -1.5606266E+01 | 3.5770822E+00 | 4.5460492E-02 |
| 7 | -1.3383419E+03 | 1.704628E+03 | -1.5721431E+03 | 1.0193764E+03 | -4.3976632E+02 | 1.1314568E+02 | -1.311878E+01 |
| 8 | -2.4088766E+02 | 2.6873205E+02 | -2.186672E+02 | 1.2681453E+02 | -4.996113E+01 | 1.2028805E+01 | -1.3351244E+00 |
| 9 | 9.2219109E+01 | -8.8379855E+01 | 6.1746727E+01 | -3.0420613E+01 | 9.9672623E+00 | -1.9426319E+00 | 1.7001489E-01 |
| 10 | 1.4992104E+01 | -1.0320218E+01 | 5.0434954E+00 | -1.7026101E+00 | 3.7684312E-01 | -4.9146486E-02 | 2.8609767E-03 |
| 11 | -4.2717179E+00 | 2.6559612E+00 | -1.173989E+00 | 3.6091112E-01 | -7.349052E-02 | 8.9171564E-03 | -4.8732945E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.805 | mm | 0.0224 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.601 | mm | 0.0448 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.949 | mm | 0.144 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.99 | mm | 0.0159 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.015 | mm | 0.0161 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.346 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

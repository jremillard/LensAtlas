# Miniature camera lens, 8 elements, 6.96 mm, f/1.78

- lens: US12197040B2/embodiment-1
- source: US12197040B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.96
- f_number: 1.78
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
image capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal
length is 6.96 mm at f/1.78, with a half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.83 | air | stop |
| 2 | 2.6571 | 1.129 | 1.545 / 56.1 | element 1, asphere |
| 3 | 13.9492 | 0.223 | air | asphere |
| 4 | 12.0636 | 0.369 | 1.669 / 19.5 | element 2, asphere |
| 5 | 5.3003 | 0.539 | air | asphere |
| 6 | 64.5786 | 0.371 | 1.669 / 19.5 | element 3, asphere |
| 7 | 28.7827 | 0.165 | air | asphere |
| 8 | 43.847 | 0.784 | 1.544 / 56 | element 4, asphere |
| 9 | -20.4194 | -0.259 | air | asphere |
| 10 | infinity | 0.885 | air |  |
| 11 | 8.6501 | 0.584 | 1.587 / 28.3 | element 5, asphere |
| 12 | -29.1545 | 0.464 | air | asphere |
| 13 | -7.68 | 0.604 | 1.587 / 28.3 | element 6, asphere |
| 14 | -6.9545 | 0.1 | air | asphere |
| 15 | -20.8756 | 0.515 | 1.587 / 28.3 | element 7, asphere |
| 16 | 3.7809 | 0.145 | air | asphere |
| 17 | 3.3238 | 0.555 | 1.587 / 28.3 | element 8, asphere |
| 18 | 3.2722 | 0.5 | air | asphere |
| 19 | infinity | 0.21 | 1.517 / 64.2 |  |
| 20 | infinity | 0.409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.839555 | 5.63535E-03 | 6.60261E-04 | -1.86719E-04 | 1.93691E-04 | -8.85955E-05 | 2.05337E-05 | -2.09629E-06 |
| 3 | -66.1204 | -5.02941E-03 | 2.6291E-03 | -6.67057E-04 | 4.82685E-05 | 9.31175E-06 | -2.11583E-06 | 0 |
| 4 | 20.6255 | -1.58126E-02 | 8.72657E-03 | -1.6573E-03 | -2.2389E-04 | 2.60527E-04 | -6.16462E-05 | 5.83927E-06 |
| 5 | 5.29351 | -1.02119E-02 | 6.84033E-03 | 1.53561E-04 | -2.03966E-03 | 1.40808E-03 | -4.35867E-04 | 5.95504E-05 |
| 6 | 33.0551 | -2.60756E-02 | 3.95675E-03 | -8.57307E-03 | 6.55817E-03 | -3.35791E-03 | 1.00184E-03 | -1.16413E-04 |
| 7 | 37.0641 | -3.40279E-02 | 1.53011E-02 | -1.84558E-02 | 1.34374E-02 | -6.65751E-03 | 2.15939E-03 | -3.75331E-04 |
| 8 | 81.4439 | -2.67118E-02 | 1.58262E-02 | -1.14573E-02 | 6.51235E-03 | -3.1739E-03 | 1.22634E-03 | -2.98281E-04 |
| 9 | 77.6809 | -2.62452E-02 | 8.46968E-03 | -4.73455E-03 | 2.65367E-03 | -1.08219E-03 | 2.74449E-04 | -4.02263E-05 |
| 11 | -60.1288 | -1.37121E-02 | 1.14666E-02 | -1.58126E-02 | 9.82802E-03 | -3.87369E-03 | 9.73157E-04 | -1.49563E-04 |
| 12 | -0.618577 | -1.48612E-02 | 2.5448E-02 | -2.53782E-02 | 1.32353E-02 | -4.46308E-03 | 9.99825E-04 | -1.45572E-04 |
| 13 | -70.1829 | -2.51397E-02 | 2.74075E-02 | -2.20748E-02 | 9.60678E-03 | -2.58187E-03 | 4.39113E-04 | -4.6786E-05 |
| 14 | -99 | -2.31892E-02 | 8.13093E-03 | -7.2449E-03 | 3.66555E-03 | -1.02191E-03 | 1.69156E-04 | -1.71228E-05 |
| 15 | 19.7767 | -4.11638E-02 | 7.18838E-03 | -8.44105E-04 | 7.98061E-05 | 1.01498E-05 | -4.85664E-06 | 7.25231E-07 |
| 16 | -65.3598 | -9.46592E-03 | 3.18454E-03 | 1.65439E-04 | -3.80455E-04 | 1.04011E-04 | -1.44784E-05 | 1.20656E-06 |
| 17 | -45.7091 | 1.87219E-02 | -2.41936E-02 | 1.13236E-02 | -2.97609E-03 | 4.91754E-04 | -5.38241E-05 | 3.99865E-06 |
| 18 | -0.67117 | -2.53999E-02 | -2.97245E-03 | 2.13823E-03 | -4.76232E-04 | 6.0251E-05 | -4.74397E-06 | 2.32663E-07 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 |
| 7 | 2.61026E-05 | 0 | 0 | 0 | 0 |
| 8 | 3.89015E-05 | -2.0742E-06 | 0 | 0 | 0 |
| 9 | 2.95888E-06 | -6.18211E-08 | 0 | 0 | 0 |
| 11 | 1.26667E-05 | -4.46781E-07 | 0 | 0 | 0 |
| 12 | 1.31598E-05 | -6.69543E-07 | 1.46365E-08 | 0 | 0 |
| 13 | 3.01416E-06 | -1.07162E-07 | 1.612E-09 | 0 | 0 |
| 14 | 1.0441E-06 | -3.53344E-08 | 5.11128E-10 | 0 | 0 |
| 15 | -5.82554E-08 | 2.70246E-09 | -6.84754E-11 | 7.36433E-13 | 0 |
| 16 | -6.25936E-08 | 1.98381E-09 | -3.51968E-11 | 2.68006E-13 | 0 |
| 17 | -2.02582E-07 | 6.89154E-09 | -1.50586E-10 | 1.90966E-12 | -1.06847E-14 |
| 18 | -6.54308E-09 | 6.84186E-11 | 1.41696E-12 | -4.98724E-14 | 4.32994E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.96 | mm | 0.0278 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.82 | mm | 0.0466 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.45 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -77.94 | mm | 0.624 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 25.72 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.43 | mm | 0.0914 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 95.85 | mm | 0.767 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.41 | mm | 0.0433 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 120.48 | mm | 0.964 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.9 deg | 5.64 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 6.04277): the printed height may be that of the image sensor,
  or a rounded field angle.

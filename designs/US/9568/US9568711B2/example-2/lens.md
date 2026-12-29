# Miniature camera lens, 5 elements, 3.79 mm

- lens: US9568711B2/example-2
- source: US9568711B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.4
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.79 mm.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.7111 | 0.65 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -38.4983 | 0.04 | air | asphere |
| 4 | 27.8449 | 0.28 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.2507 | 0.46 | air | asphere |
| 6 | -50.5759 | 0.28 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 17.318 | 0.25 | air | asphere |
| 8 | -3.5641 | 0.69 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.8444 | 0.3 | air | asphere |
| 10 | -8.2232 | 0.32 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.2919 | 0.55 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.188068 | -7.3103389E-02 | 7.1669191E-01 | -5.1734138E+00 | 3.5997253E+01 | -2.0909788E+02 | 8.9907338E+02 | -2.7872866E+03 |
| 3 | 17.839814 | -1.357504E-01 | 6.5876206E-01 | -1.1884781E+00 | -1.2584647E+00 | 8.5607784E+00 | -9.9315492E+00 | -4.5879059E+00 |
| 4 | -2940.1229 | -4.4885957E-02 | 8.9944179E-02 | -2.2780119E-01 | 9.2348637E+00 | -8.3478667E+01 | 4.0360259E+02 | -1.2737372E+03 |
| 5 | -0.78541312 | 3.6296691E-02 | -4.7865886E-01 | 2.1508705E+00 | -4.4493128E+00 | 1.9301237E+00 | 9.0706403E+00 | -1.5177952E+01 |
| 6 | -36905980 | -8.8881418E-02 | 6.3214308E-01 | -3.7300664E+00 | 7.1255506E+00 | -2.8884324E+00 | -1.2921242E+01 | 2.1360755E+01 |
| 7 | 23.039523 | 1.0527561E-02 | -5.4485188E-01 | 3.7506998E+00 | -2.4625106E+01 | 1.1074963E+02 | -3.5932525E+02 | 8.5583778E+02 |
| 8 | -0.50467546 | -5.9454329E-02 | 1.3950824E-01 | 5.8633134E-01 | -6.6580655E+00 | 2.9526491E+01 | -8.5052585E+01 | 1.7657874E+02 |
| 9 | -1.20111296 | 2.4617519E-02 | 2.96386E-01 | -7.507735E-01 | 4.1973058E+00 | -1.7080488E+01 | 4.4001783E+01 | -7.8899424E+01 |
| 10 | -2.9934024 | -1.0081532E-01 | 4.2197981E-01 | -1.1992691E+00 | 3.1803852E+00 | -7.3316999E+00 | 1.310981E+01 | -1.7401077E+01 |
| 11 | -0.9938096329 | 1.6913983E-02 | -8.9804171E-01 | 1.5872196E+00 | -2.0805948E+00 | 3.0350106E+00 | -4.5478982E+00 | 5.4653253E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 6.2918274E+03 | -1.0438286E+04 | 1.2664584E+04 | -1.0950308E+04 | 6.3801222E+03 | -2.2376351E+03 | 3.5552547E+02 |
| 3 | 1.250958E+01 | -1.8252878E+00 | 1.2018879E+01 | -4.7117866E+01 | 5.2029299E+01 | -2.3106772E+01 | 3.3107258E+00 |
| 4 | 2.8491238E+03 | -4.6716505E+03 | 5.6165812E+03 | -4.8167927E+03 | 2.7792166E+03 | -9.6211312E+02 | 1.5022597E+02 |
| 5 | 4.9488901E+00 | 7.2660749E-03 | 1.3114645E+01 | -1.4342419E+01 | -4.3907441E+00 | 1.2295988E+01 | -4.6749594E+00 |
| 6 | -5.1770436E+00 | -8.5745828E+00 | -8.0452423E+00 | 2.6218286E+01 | -1.8463386E+01 | 4.2902841E+00 | 5.1834895E-02 |
| 7 | -1.5031472E+03 | 1.9394051E+03 | -1.8119023E+03 | 1.1900926E+03 | -5.2008418E+02 | 1.3554577E+02 | -1.5923693E+01 |
| 8 | -2.7055068E+02 | 3.057446E+02 | -2.5201463E+02 | 1.4805268E+02 | -5.9085549E+01 | 1.4410739E+01 | -1.6200996E+00 |
| 9 | 1.0357528E+02 | -1.0055218E+02 | 7.1163493E+01 | -3.5515133E+01 | 1.1787702E+01 | -2.3271747E+00 | 2.0643507E-01 |
| 10 | 1.6838279E+01 | -1.1741603E+01 | 5.8126363E+00 | -1.9877485E+00 | 4.4566439E-01 | -5.8878456E-02 | 3.4731448E-03 |
| 11 | -4.7977551E+00 | 3.0217632E+00 | -1.3530285E+00 | 4.2135351E-01 | -8.691277E-02 | 1.0682752E-02 | -5.9133165E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.43 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

# Miniature camera lens, 6 elements, 2.816 mm

- lens: US9235200B2/example-2
- source: US9235200B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.816
- f_number: 2.31
- half_field_deg: 46.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.816 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.50979 | 0.283 | 1.63351 / 23.63 | element 1, asphere |
| 2 | 2.2856 | 0.145 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 2.77972 | 0.432 | 1.54492 / 55.89 | element 2, asphere |
| 5 | -2.6635 | 0.463 | air | asphere |
| 6 | -1.52436 | 0.279 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 58.41343 | 0.07 | air | asphere |
| 8 | -8.02802 | 0.455 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -2.56893 | 0.07 | air | asphere |
| 10 | 19.85376 | 0.716 | 1.54492 / 55.89 | element 5, asphere |
| 11 | -1.08324 | 0.089 | air | asphere |
| 12 | 1.44363 | 0.406 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.61236 | 0.6 | air | asphere |
| 14 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.65763216 | 4.7955256E-03 | -2.4378386E-02 | 2.2607401E-01 | -4.7324126E-01 | 1.9299721E-01 | 5.8364712E-01 | -9.3484693E-01 |
| 2 | -5.6185006 | 1.1176244E-02 | 1.3109307E-02 | 7.5273471E-01 | -9.4859337E-01 | -3.708805E+00 | 1.5109182E+01 | -2.0672208E+01 |
| 4 | -14.234387 | -2.1956937E-02 | 2.8445023E-01 | -6.3017335E-01 | 1.0297195E+00 | -4.5054723E-01 | -1.5054665E+00 | 2.138131E+00 |
| 5 | -0.67458573 | 8.5144448E-04 | -1.8308269E-01 | -2.7061386E-03 | 9.684915E-02 | -2.19069E-01 | -7.2526701E-01 | 1.7128359E+00 |
| 6 | -6.0499368 | -6.2236975E-02 | -7.6818916E-01 | 7.4329403E-01 | -1.3873223E+00 | 5.4151265E-01 | 3.8217159E+00 | -5.9512881E+00 |
| 7 | -45.439362 | -8.2784753E-02 | -1.0152364E+00 | 1.8283647E+00 | -1.3795404E+00 | 5.5628169E-01 | -1.7899172E-01 | 2.2183639E-01 |
| 8 | 22.060852 | -1.2064487E-01 | -2.426483E-01 | -3.5517199E-01 | 3.1373127E+00 | -3.9807663E+00 | 9.4764224E-01 | 1.13062E+00 |
| 9 | -11.425306 | -1.8633609E-01 | 1.1021112E-01 | -9.3255137E-01 | 1.8609904E+00 | -8.4121443E-01 | -3.2098683E-01 | -3.5620722E-02 |
| 10 | -11.988052 | -1.1799638E-01 | -1.2326347E-01 | -5.0151872E-02 | 2.8171551E-01 | -8.4151524E-03 | -1.3735066E-01 | -5.3131096E-02 |
| 11 | -2.5484252 | -3.3273226E-01 | 7.610808E-01 | -7.8888196E-01 | 1.6632064E-01 | 1.602451E-01 | -7.4227688E-03 | -4.2807336E-02 |
| 12 | -4.4522178 | -3.3019415E-01 | 4.6009784E-02 | -6.0976993E-02 | 2.2945714E-01 | -1.7848173E-01 | 6.1173122E-02 | -1.0003878E-02 |
| 13 | -3.3210494 | 2.9029131E-02 | -3.8177116E-01 | 3.8371564E-01 | -1.351006E-01 | -1.6901303E-02 | 2.752715E-02 | -7.8636367E-03 |

| surface | A10 |
|---|---|
| 1 | 3.9708459E-01 |
| 2 | 1.0574733E+01 |
| 4 | -9.1341271E-01 |
| 5 | -1.1977206E+00 |
| 6 | 2.7145766E+00 |
| 7 | -1.5912357E-01 |
| 8 | -5.6550129E-01 |
| 9 | 1.982882E-01 |
| 10 | 6.0620174E-02 |
| 11 | 7.3680579E-03 |
| 12 | 6.3581497E-04 |
| 13 | 7.6244112E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.816 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.153 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

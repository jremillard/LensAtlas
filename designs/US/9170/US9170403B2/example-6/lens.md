# Miniature camera lens, 5 elements, 3.21 mm

- lens: US9170403B2/example-6
- source: US9170403B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.03
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.21 mm.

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
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.39903 | 0.369 | 1.53391 / 55.89 | element 1, asphere |
| 2 | 2.63154 | 0.06 | air | asphere |
| 3 | infinity | 0.204 | air | stop |
| 4 | 4.19278 | 0.304 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.28193 | 0.078 | air | asphere |
| 6 | 3.21358 | 0.535 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -7.73601 | 0.324 | air | asphere |
| 8 | 16.9292 | 0.516 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -2.06645 | 0.297 | air | asphere |
| 10 | -4.75578 | 0.587 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 1.42605 | 0.535 | air | asphere |
| 12 | infinity | 0.092 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.135 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.028937 | 6.03787E-03 | 1.42557E-02 | -6.13109E-01 | 2.67704E+00 | -5.20194E+00 | 4.36229E+00 | -6.70385E-01 |
| 2 | 5.10745 | 1.32515E-02 | -1.65147E-01 | 1.50165E-01 | -5.70811E-01 | 1.14517E+00 | -1.4184E+00 | 7.24098E-01 |
| 4 | 2.9025 | 1.01177E-01 | -1.31913E+00 | 5.59261E+00 | -1.66567E+01 | 2.90027E+01 | -2.84159E+01 | 1.33878E+01 |
| 5 | -18.7723 | 1.33966E-01 | -1.29417E+00 | 5.31007E+00 | -1.30819E+01 | 1.91766E+01 | -1.67309E+01 | 8.08876E+00 |
| 6 | -7.85439 | -2.77972E-02 | 2.93155E-02 | -9.4883E-01 | 3.9855E+00 | -7.88187E+00 | 8.2196E+00 | -4.19196E+00 |
| 7 | 35.2037 | -1.03544E-01 | 6.79746E-01 | -3.46999E+00 | 8.29338E+00 | -1.1487E+01 | 9.21496E+00 | -3.92526E+00 |
| 8 | 5.04397 | 4.54294E-02 | -3.80416E-01 | 7.27469E-01 | -1.46057E+00 | 1.64737E+00 | -9.96182E-01 | 2.15621E-01 |
| 9 | -5.14158 | -1.86895E-03 | -3.49088E-02 | -3.0659E-01 | 1.07308E+00 | -1.82181E+00 | 1.67182E+00 | -7.37675E-01 |
| 10 | -1.0295912 | 6.06641E-02 | -6.33096E-01 | 5.44354E-01 | -3.03943E-02 | -1.39059E-01 | 8.98514E-02 | -2.87036E-02 |
| 11 | -7 | 6.36986E-02 | -4.01231E-01 | 4.42139E-01 | -1.88135E-01 | -3.27926E-03 | 3.12722E-02 | -1.04113E-02 |

| surface | A10 |
|---|---|
| 1 | -7.59787E-01 |
| 2 | -2.21301E-01 |
| 4 | -1.8154E+00 |
| 5 | -1.61224E+00 |
| 6 | 7.76091E-01 |
| 7 | 6.85804E-01 |
| 8 | 1.92204E-02 |
| 9 | 1.20452E-01 |
| 10 | 3.32668E-03 |
| 11 | 1.12645E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.73 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

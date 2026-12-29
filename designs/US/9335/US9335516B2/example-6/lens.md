# Miniature camera lens, 5 elements, 3.843 mm

- lens: US9335516B2/example-6
- source: US9335516B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.843
- f_number: 2.4
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.843 mm.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.36426 | 0.647 | 1.544 / 55.9 | element 1, asphere |
| 3 | 18.14375 | 0.08 | air | asphere |
| 4 | -28.85319 | 0.21 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.77563 | 0.406 | air | asphere |
| 6 | -21.51869 | 0.238 | 1.65 / 21.4 | element 3, asphere |
| 7 | -11.4509 | 0.364 | air | asphere |
| 8 | -2.05464 | 0.574 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.03765 | 0.297 | air | asphere |
| 10 | 20.06432 | 0.504 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.29036 | 0.551 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.4006377 | 2.2172628E-01 | -1.2407953E-01 | 1.3575886E-01 | -8.3195209E-02 | 3.9895256E-02 | -9.8107378E-03 |
| 3 | 0 | -4.5816987E-02 | 1.240061E-01 | -1.459902E-01 | 2.0454782E-01 | -2.7379359E-01 | 1.7253749E-01 |
| 4 | -9.9999989 | -5.3462678E-02 | 2.2277804E-01 | -4.5071228E-02 | -4.5274167E-01 | 6.5193559E-01 | -2.7293723E-01 |
| 5 | -1.65797776 | 2.8145658E-02 | 1.6560053E-01 | -3.5004945E-02 | -1.4745114E-01 | 2.0998357E-01 | 4.3756024E-02 |
| 6 | 451.10611 | -1.510837E-01 | -1.0073188E-01 | 1.9916719E-01 | -1.4039032E-01 | 5.6236977E-02 | 0 |
| 7 | 92.98822 | -1.0706321E-01 | -6.355715E-02 | 9.3853112E-02 | -2.0036792E-02 | 1.9382039E-02 | 0 |
| 8 | 0.8534786 | 7.8723363E-02 | 1.5488795E-02 | -1.7474253E-01 | 2.1764941E-01 | -1.1202135E-01 | 2.2671933E-02 |
| 9 | -3.5739608 | -2.4392438E-02 | 5.451684E-02 | -7.7444005E-02 | 4.773704E-02 | -1.2924309E-02 | 1.0797829E-03 |
| 10 | 0 | -2.6646448E-02 | -1.9148505E-02 | 8.3518124E-03 | -6.6539755E-04 | -1.1204555E-04 | 1.5702424E-05 |
| 11 | -7.9217794 | -4.6782156E-02 | 1.2516841E-02 | -4.6597727E-03 | 1.0382126E-03 | -1.3650096E-04 | 8.0180736E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.843 | mm | 0.0154 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.08 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

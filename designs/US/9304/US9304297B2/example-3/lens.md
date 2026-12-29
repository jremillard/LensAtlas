# Miniature camera lens, 6 elements, 2.88 mm

- lens: US9304297B2/example-3
- source: US9304297B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.85
- half_field_deg: 48.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.50055 | 0.331 | 1.53385 / 53.84 | element 1, asphere |
| 2 | -4.14693 | 0.07 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 2.58396 | 0.787 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -1.11572 | 0.089 | air | asphere |
| 6 | -1.95449 | 0.42 | 1.63351 / 23.63 | element 3, asphere |
| 7 | -24.44208 | 0.52 | air | asphere |
| 8 | -1.03995 | 0.726 | 1.53385 / 53.84 | element 4, asphere |
| 9 | -0.85719 | 0.07 | air | asphere |
| 10 | 3.09971 | 0.459 | 1.63351 / 23.63 | element 5, asphere |
| 11 | 1.42654 | 0.226 | air | asphere |
| 12 | 1.78419 | 0.461 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.57941 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.358 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.00000990000000001 | 6.7213567E-03 | 1.0166439E-03 | -4.8126682E-03 | -9.0380484E-03 | -9.6200421E-03 | 6.7875553E-03 | 4.3098383E-02 |
| 2 | -2.0000021 | -1.1365588E-03 | 6.8121856E-03 | 2.3773362E-02 | 1.1926176E-02 | -1.294048E-01 | -1.7515981E-01 | -7.2517081E-02 |
| 4 | -23.264889 | -1.1396439E-02 | 2.6465678E-01 | -5.1205546E-01 | 4.3177131E-01 | -1.2352807E-01 | -4.6224772E-01 | 6.2187108E-01 |
| 5 | -0.17627169 | 1.6840234E-01 | -4.5336119E-02 | 1.2410894E-01 | -2.2728276E-01 | -1.0581107E-01 | 5.3635607E-02 | -1.168421E-01 |
| 6 | -3.8437876 | 2.1002534E-01 | -1.973928E-01 | 9.0603548E-02 | -3.2184709E-01 | -1.3950179E-01 | 2.6315605E-01 | -2.0862892E-02 |
| 7 | -10.3856615 | 6.4736154E-02 | -1.1312023E-01 | 4.2458113E-01 | -9.9582357E-01 | 8.6614684E-01 | -2.4433775E-01 | -2.5635384E-02 |
| 8 | -0.78354142 | -2.1923833E-01 | 1.1058218E+00 | -3.1288534E+00 | 5.0968442E+00 | -4.205631E+00 | 1.2422729E+00 | 4.5820605E-01 |
| 9 | -0.86220553 | -1.3562726E-01 | 7.7650503E-01 | -1.7699124E+00 | 1.9876853E+00 | -9.7821916E-01 | -6.9741869E-02 | 2.7021327E-01 |
| 10 | -1.98584835 | -5.7386704E-02 | -3.94861E-02 | -1.7851194E-02 | -2.9404065E-03 | 4.609198E-04 | 6.1137753E-04 | 1.4169785E-05 |
| 11 | -0.86122199 | -1.9213945E-01 | -7.2642457E-03 | 9.3408978E-04 | -1.8242681E-03 | -7.2067221E-04 | -3.0483676E-04 | 1.0178395E-04 |
| 12 | -1.28183201 | 4.617276E-02 | -5.3640816E-01 | 4.7134414E-01 | -1.3919163E-01 | -4.0829958E-02 | 4.2466092E-02 | -1.1312178E-02 |
| 13 | -10.1163041 | 8.0008976E-02 | -2.2966178E-01 | 1.2167515E-01 | 2.965014E-02 | -6.0358549E-02 | 2.7534642E-02 | -5.611623E-03 |

| surface | A10 |
|---|---|
| 1 | -1.6143061E-02 |
| 2 | 7.9405434E-01 |
| 4 | -3.1655513E-01 |
| 5 | 2.7480723E-01 |
| 6 | 1.1631384E-01 |
| 7 | 6.7489582E-03 |
| 8 | -2.8839127E-01 |
| 9 | -6.3597833E-02 |
| 10 | -8.7699239E-04 |
| 11 | 2.5052379E-04 |
| 12 | 1.0288691E-03 |
| 13 | 4.2827612E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.85 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

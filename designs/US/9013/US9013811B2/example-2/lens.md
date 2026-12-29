# Miniature camera lens, 4 elements, 6.618 mm

- lens: US9013811B2/example-2
- source: US9013811B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.618
- f_number: 2.29
- half_field_deg: 27.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
using the same". It has 4 elements and 6 aspheric surfaces. The focal length is 6.618 mm.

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
- Half field: 27.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.2857 | 1.972 | 1.48749 / 70.23 | element 1 |
| 2 | 2.7714 | 1.001 | air |  |
| 3 | infinity | 2.372 | air | stop |
| 4 | 6.0035 | 1.944 | 1.7725 / 49.6 | element 2, asphere |
| 5 | -12.3259 | 0.756 | air | asphere |
| 6 | 46.845 | 0.6 | 1.6336 / 23.59 | element 3, asphere |
| 7 | 3.8759 | 0.269 | air | asphere |
| 8 | 5.5625 | 1.803 | 1.53391 / 55.96 | element 4, asphere |
| 9 | -7.3751 | 6.657 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.7803220359 | 9.290544304E-05 | 5.440577575E-05 | 2.907105884E-05 | 1.786103479E-05 | 1.44051026E-05 | -2.94729361E-07 | -3.561012953E-06 |
| 5 | 0.361211787 | -3.678886793E-04 | -1.504353683E-04 | -7.063452769E-05 | -2.606767329E-05 | -5.513357923E-06 | 3.198433831E-06 | 5.204776477E-06 |
| 6 | 6.644015446 | 3.239453605E-03 | -2.475272182E-03 | -4.988083981E-05 | -6.229346414E-04 | -4.864392569E-04 | 3.906081366E-05 | 3.344460658E-04 |
| 7 | -1.016787447 | 1.769018421E-02 | 3.105698654E-03 | -3.073348234E-03 | -1.729071335E-03 | -1.166062041E-03 | 2.681106833E-04 | 6.374428212E-04 |
| 8 | -4.476505607 | 2.022626983E-02 | 5.177164279E-03 | -4.399676764E-04 | -1.581158893E-03 | -1.27551646E-04 | -6.950005501E-04 | 6.883862747E-04 |
| 9 | -6.627672447 | 4.518156438E-03 | 7.67952107E-04 | -5.128820438E-04 | 4.546865685E-04 | 2.291539248E-04 | -9.480460588E-05 | -1.81438364E-07 |

| surface | A10 |
|---|---|
| 4 | 8.00636984E-07 |
| 5 | -1.712187847E-06 |
| 6 | -9.879670687E-05 |
| 7 | -1.88783249E-04 |
| 8 | -1.419354128E-04 |
| 9 | 4.938157125E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.6178 | mm | 0.0265 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.4728 | mm | 0.0598 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.4794 | mm | 0.0438 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.7054 | mm | 0.0536 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.2418 | mm | 0.0499 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.4866 | mm | 0.0299 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: radii, conic
  constants, distance to the image, aspheric terms, stop.
- R of surface 6 is printed as 48.845; it is read as 46.845, which matches the printed curvature
  0.021347, f, f3 and Bf.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

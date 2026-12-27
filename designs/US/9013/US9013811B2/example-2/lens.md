# Camera lens, 4 elements, 6.618 mm

- lens: US9013811B2/example-2
- source: US9013811B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.618
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus using the
same". It has 4 elements and 5 aspheric surfaces. The focal length is 6.618 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.2857 | 1.972 | 1.48749 / 70.23 | element 1 |
| 2 | 2.7714 | 1.001 | air |  |
| 3 | infinity | 2.372 | air |  |
| 4 | 6.0035 | 1.944 | 1.7725 / 49.6 | element 2, asphere |
| 5 | -12.3259 | 0.756 | air | asphere |
| 6 | 48.845 | 0.6 | 1.6336 / 23.59 | element 3, asphere |
| 7 | 3.8759 | 0.269 | air | asphere |
| 8 | 5.5625 | 1.803 | 1.53391 / 55.96 | element 4 |
| 9 | -7.3751 | 6.657 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.03834 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 9.290544304E-05 | 5.440577575E-05 | 2.907105884E-05 | 1.786103479E-05 | 1.44051026E-05 | -2.94729361E-07 | -3.561012953E-06 |
| 5 | 0 | -3.678886793E-04 | -1.504353683E-04 | -7.063452769E-05 | -2.606767329E-05 | -5.513357923E-06 | 3.198433831E-06 | 5.204776477E-06 |
| 6 | 0 | 3.239453605E-03 | -2.475272182E-03 | -4.988083981E-05 | -6.229346414E-04 | -4.864392569E-04 | 3.906081366E-05 | 3.344460658E-04 |
| 7 | 0 | 0 | 0 | -3.073348234E-03 | -1.729071335E-03 | -1.166062041E-03 | 0 | 0 |
| 9 | 0 | 1.769018421E-02 | 3.105698654E-03 | -4.399676764E-04 | -1.581158893E-03 | -1.27551646E-04 | 2.681106833E-04 | 6.374428212E-04 |

| surface | A10 |
|---|---|
| 4 | 8.00636984E-07 |
| 5 | -1.712187847E-06 |
| 6 | 0 |
| 7 | 0 |
| 9 | -9.879670687E-05 |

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

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 7.52498). The
  patent means something else, or the number was misread.

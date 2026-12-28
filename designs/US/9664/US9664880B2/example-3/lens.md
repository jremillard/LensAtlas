# Miniature camera lens, 5 elements, 4.139 mm, f/2.18

- lens: US9664880B2/example-3
- source: US9664880B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.139
- f_number: 2.18
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.139
mm at f/2.18, with a half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.209 | air | stop |
| 2 | 1.52586 | 0.729 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -12.82796 | 0.047 | air | asphere |
| 4 | 86.44718 | 0.274 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.53833 | 0.471 | air | asphere |
| 6 | -57.58008 | 0.276 | 1.63351 / 23.63 | element 3, asphere |
| 7 | -271.51584 | 0.299 | air | asphere |
| 8 | -2.34243 | 0.684 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.01046 | 0.29 | air | asphere |
| 10 | 3.29316 | 0.304 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 0.97829 | 0.543 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.615 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.23939274 | 1.8013197E-01 | -3.5080807E+00 | 3.507283E+01 | -2.2420291E+02 | 9.8667717E+02 | -3.0959981E+03 | 7.0764082E+03 |
| 3 | 5.6542484 | -1.6193216E-01 | 7.8827469E-01 | -3.455097E+00 | 9.2324617E+00 | -9.5919241E+00 | -4.2291856E+00 | 1.2899764E+01 |
| 4 | -348648.51 | -2.0789592E-01 | 1.5123064E-01 | 9.7752461E+00 | -9.005012E+01 | 4.414215E+02 | -1.4139496E+03 | 3.2058956E+03 |
| 5 | 1.387431 | -1.5390405E-01 | 6.8238913E-01 | -1.6493256E+00 | 6.1148601E-01 | 7.6659615E+00 | -1.5556316E+01 | 7.3497739E+00 |
| 6 | -73713.647 | -1.1545524E-01 | -1.8035679E+00 | 6.3430045E+00 | -6.5418892E+00 | -9.0515039E+00 | 2.3124174E+01 | -7.1615663E+00 |
| 7 | 54012.271 | -5.4324249E-01 | 3.8363133E+00 | -2.585461E+01 | 1.1916335E+02 | -3.9342339E+02 | 9.4995656E+02 | -1.6905362E+03 |
| 8 | -9.5974849 | -2.3624405E-01 | 1.2171747E+00 | -7.5921328E+00 | 3.1973888E+01 | -9.3142637E+01 | 1.9618678E+02 | -3.0446458E+02 |
| 9 | -2.9728773 | -1.5469286E-01 | -3.3403795E-01 | 4.3713945E+00 | -1.852883E+01 | 4.8225638E+01 | -8.7566817E+01 | 1.1651526E+02 |
| 10 | -166.53218 | -2.6524586E-02 | -9.6611765E-01 | 3.4368678E+00 | -7.9820294E+00 | 1.4356946E+01 | -1.9322443E+01 | 1.8943019E+01 |
| 11 | -4.0941325 | -7.6322721E-01 | 1.5407165E+00 | -2.1676839E+00 | 3.2746815E+00 | -4.9848337E+00 | 6.0673909E+00 | -5.3967558E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -1.1895691E+04 | 1.4624057E+04 | -1.2810113E+04 | 7.5615482E+03 | -2.6870831E+03 | 4.3263315E+02 |
| 3 | -3.2495187E+00 | 1.4211528E+01 | -5.4342233E+01 | 6.192963E+01 | -2.8130977E+01 | 4.052671E+00 |
| 4 | -5.3235081E+03 | 6.4837483E+03 | -5.6367923E+03 | 3.2959493E+03 | -1.1543534E+03 | 1.8196227E+02 |
| 5 | 8.3873198E-01 | 1.1682145E+01 | -1.5199625E+01 | -3.0885669E+00 | 9.6642183E+00 | -2.705346E+00 |
| 6 | -9.4001433E+00 | -1.2275913E+01 | 3.3582864E+01 | -2.0628335E+01 | 3.7596239E+00 | -9.1587722E-02 |
| 7 | 2.2102066E+03 | -2.0922987E+03 | 1.3922535E+03 | -6.1627029E+02 | 1.6281393E+02 | -1.947708E+01 |
| 8 | 3.4847103E+02 | -2.910418E+02 | 1.7326383E+02 | -7.000913E+01 | 1.7263612E+01 | -1.9626527E+00 |
| 9 | -1.1462316E+02 | 8.21659E+01 | -4.1540057E+01 | 1.3970659E+01 | -2.7892915E+00 | 2.4810068E-01 |
| 10 | -1.3378663E+01 | 6.7106494E+00 | -2.3250434E+00 | 5.2826756E-01 | -7.0917296E-02 | 4.2837887E-03 |
| 11 | 3.4438373E+00 | -1.5622349E+00 | 4.9290206E-01 | -1.0300502E-01 | 1.2828648E-02 | -7.2048908E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.139 | mm | 0.0166 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.548 | mm | 0.0204 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.133 | mm | 0.0331 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -115.411 | mm | 0.923 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.761 | mm | 0.0221 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.678 | mm | 0.0214 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.359 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

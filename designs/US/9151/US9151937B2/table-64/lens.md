# Microscope objective for a close object, 11 elements, 5.34 mm, magnification 3.56, NA 0.6

- lens: US9151937B2/table-64
- source: US9151937B2
- example: TABLE-US-00064 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.34
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 5.34 mm, the magnification
-3.56 and the numerical aperture on the side of the object 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.8776 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.6.
- Field: object heights up to 1.5449.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.599 | 5.93 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -19.840 | 0.05 | air | asphere |
| 3 | 17.840 | 5.28 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -14.375 | 0.06 | air | asphere |
| 5 | 7.961 | 3.54 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -22.188 | 0.05 | air | asphere |
| 7 | 52.926 | 2.61 | 1.61800 / 63.33 | element 4 |
| 8 | -8.538 | 0.5 | 1.72047 / 34.71 | element 5 |
| 9 | 11.099 | 0.96 | air |  |
| 10 | infinity | 0.66 | air | stop |
| 11 | -15.771 | 0.5 | 1.72047 / 34.71 | element 6 |
| 12 | 10.927 | 2.65 | 1.61800 / 63.33 | element 7 |
| 13 | -21.930 | 0.05 | air |  |
| 14 | 12.592 | 4.04 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -13.902 | 15.89 | air | asphere |
| 16 | -7.470 | 7.77 | 1.58364 / 30.30 | element 9, asphere |
| 17 | -6.239 | 3.85 | air | asphere |
| 18 | -13.303 | 2.4 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -20.860 | 0.3 | air | asphere |
| 20 | 6.006 | 4.42 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 2.794 | 5 | air | asphere |
| 22 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.559 | -3.07798E-03 | 7.19063E-04 | -1.43633E-04 | 0 |
| 2 | 8.617 | -1.24859E-03 | 1.39145E-05 | -4.33338E-07 | 0 |
| 3 | -1.217 | 2.14714E-05 | 4.97776E-07 | 6.93013E-09 | 0 |
| 4 | -5.042 | 7.67295E-05 | 3.42831E-06 | -3.37151E-08 | 0 |
| 5 | -2.297 | -6.04721E-05 | -3.09153E-06 | 4.84282E-08 | 0 |
| 6 | 3.319 | -8.28348E-05 | -6.61324E-07 | 3.2462E-08 | 0 |
| 14 | -2.342 | -9.16209E-05 | 8.36992E-07 | -4.4506E-09 | 0 |
| 15 | -0.501 | -1.6222E-05 | -5.10344E-07 | -3.96678E-09 | 0 |
| 16 | -0.081 | -1.7472E-04 | 6.86575E-06 | -9.76272E-08 | 0 |
| 17 | -1.09 | 1.45428E-04 | -1.07366E-06 | -5.76918E-09 | 0 |
| 18 | -35.703 | 2.12538E-04 | -2.80559E-06 | -1.821E-08 | -2.49815E-12 |
| 19 | -1.24 | -1.24964E-04 | -2.05558E-07 | -4.46527E-09 | -7.30148E-11 |
| 20 | -4.876 | -8.70533E-04 | 5.71807E-06 | 5.33843E-08 | -2.87801E-10 |
| 21 | -1.928 | -3.56431E-04 | 1.04471E-05 | -2.60887E-07 | 3.89803E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.34 | mm | 0.0214 | printed | TABLE-US-00064 or the text next to it |
| m | magnification |  | -3.56 |  | 0.014 | printed | TABLE-US-00064 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -34.83 | mm | 0.209 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 13.39 | mm | 0.0803 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 12.27 | mm | 0.0736 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 12.09 | mm | 0.0725 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -6.63 | mm | 0.0398 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -8.89 | mm | 0.0533 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 12.18 | mm | 0.0731 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 14 | mm | 0.084 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 19.5 | mm | 0.117 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -65.98 | mm | 0.396 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -18.76 | mm | 0.113 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 7.46, 2.08 and 0.91
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 0.88 mm, object height 1.5
  mm, diameter of the stop 8.63 mm, greatest angle of a central ray at the image 15.7 degrees. This
  file gives 0.88, 1.54, 8.57 (filled by the rays at the printed numerical aperture) and 15.7.

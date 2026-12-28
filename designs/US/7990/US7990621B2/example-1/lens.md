# Projection lens, 14 elements, 1 mm, f/2.2

- lens: US7990621B2/example-1
- source: US7990621B2
- example: Example 1 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon Corporation from the patent "Projection lens and projection display
device using the same". It has 14 elements with spherical surfaces only. The focal length is 1 mm at
f/2.2, with a half field of 34.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.834 | 0.673 | 1.713 / 53.9 | element 1 |
| 2 | 11.954 | 0.009 | air |  |
| 3 | 2.822 | 0.149 | 1.713 / 53.9 | element 2 |
| 4 | 1.63 | 0.517 | air |  |
| 5 | 4.781 | 0.117 | 1.497 / 81.5 | element 3 |
| 6 | 1.704 | 0.567 | air |  |
| 7 | -4.245 | 0.097 | 1.8467 / 23.8 | element 4 |
| 8 | 2.207 | 1.628 | air |  |
| 9 | 8.895 | 0.554 | 1.5168 / 64.2 | element 5 |
| 10 | -2.528 | 0.602 | air |  |
| 11 | 9.008 | 0.09 | 1.5891 / 61.1 | element 6 |
| 12 | 1.999 | 0.123 | air |  |
| 13 | 3.42 | 0.316 | 1.699 / 30.1 | element 7 |
| 14 | -7.991 | 0.864 | air |  |
| 15 | infinity | 1.462 | air | stop |
| 16 | -29.214 | 0.183 | 1.6034 / 38 | element 8 |
| 17 | -2.001 | 0.361 | air |  |
| 18 | -3.385 | 0.099 | 1.5688 / 56.4 | element 9 |
| 19 | 2.169 | 0.095 | air |  |
| 20 | 31.403 | 0.426 | 1.5174 / 52.4 | element 10 |
| 21 | -0.914 | 0.079 | 1.8467 / 23.8 | element 11 |
| 22 | -2.302 | 0.728 | air |  |
| 23 | infinity | 0.404 | 1.4875 / 70.2 | element 12 |
| 24 | -1.835 | 0.009 | air |  |
| 25 | 4.148 | 0.532 | 1.497 / 81.5 | element 13 |
| 26 | -2.015 | 0.095 | 1.834 / 37.2 | element 14 |
| 27 | -3.554 | 0.815 | air |  |
| 28 | infinity | 2.134 | 1.5163 / 64.1 |  |
| 29 | infinity | -0.0047 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07990621-1.ZMX` from the page
  [projectors](https://www.lens-designs.com/projectors) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 22: 0.404 here, 0.424 there.

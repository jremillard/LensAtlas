# Microscope objective, 18 elements, 1 mm

- lens: US6016226A/embodiment-1
- source: US6016226A
- example: Embodiment 1 in text.md
- type: microscope objective
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Mitutoyo Corporation from the patent "Objective lens for a microscope". It
has 18 elements with spherical surfaces only. The focal length is 1 mm, with a half field of 1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop -2.504 behind surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 1.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.996 | 2.37 | 1.84666 / 23.8 | element 1 |
| 2 | -2.359 | 1.1 | 1.72916 / 54.7 | element 2 |
| 3 | 4.68 | 3.7 | air |  |
| 4 | -7 | 3 | 1.84666 / 23.8 | element 3 |
| 5 | -3.654 | 1 | 1.72916 / 54.7 | element 4 |
| 6 | 50.143 | 10.38 | air |  |
| 7 | -105.29 | 4.4 | 1.456 / 90.3 | element 5 |
| 8 | -11.998 | 0.5 | air |  |
| 9 | -190.02 | 1 | 1.7725 / 49.6 | element 6 |
| 10 | 17.926 | 5.2 | 1.456 / 90.3 | element 7 |
| 11 | -33.12 | 0.4 | air |  |
| 12 | 87.434 | 6 | 1.497 / 81.6 | element 8 |
| 13 | -15.994 | 1.1 | 1.804 / 46.6 | element 9 |
| 14 | infinity | 0.3 | air |  |
| 15 | 21.737 | 6.7 | 1.456 / 90.3 | element 10 |
| 16 | -73.71 | 1.5 | 1.7433 / 49.2 | element 11 |
| 17 | 18.6 | 9.3 | 1.456 / 90.3 | element 12 |
| 18 | -30.654 | 0.22 | air |  |
| 19 | 41.109 | 7.9 | 1.456 / 90.3 | element 13 |
| 20 | -24.465 | 1.5 | 1.6935 / 53.3 | element 14 |
| 21 | 421 | 0.54 | air |  |
| 22 | 128.56 | 4.3 | 1.497 / 81.6 | element 15 |
| 23 | -43.495 | 0.22 | air |  |
| 24 | 39.71 | 3.1 | 1.456 / 90.3 | element 16 |
| 25 | 171.29 | 0.22 | air |  |
| 26 | 23.742 | 3 | 1.456 / 90.3 | element 17 |
| 27 | 44.992 | 0.24 | air |  |
| 28 | 16.498 | 4 | 1.755 / 52.3 | element 18 |
| 29 | 35.994 | 14.81 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 14.81 | mm | 0.0592 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06016226-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 14: inf here, 99999 there.

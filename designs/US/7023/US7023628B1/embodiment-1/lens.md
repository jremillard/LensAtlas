# Fisheye lens, 6 elements, 1.68 mm, f/2

- lens: US7023628B1/embodiment-1
- source: US7023628B1
- example: Embodiment 1 in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.68
- f_number: 2
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Compact fisheye objective lens". It has 6 elements with spherical
surfaces only. The focal length is 1.68 mm at f/2, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.99 | 1 | 1.91 / 35.47 | element 1 |
| 2 | 4.15 | 1.98 | air |  |
| 3 | 17.42 | 0.8 | 1.816 / 46.61 | element 2 |
| 4 | 3.07 | 5.32 | air |  |
| 5 | 6.26 | 1.14 | 1.917 / 21.51 | element 3 |
| 6 | 39.78 | 1.56 | air |  |
| 7 | infinity | 0.62 | air | stop |
| 8 | 9.81 | 1.82 | 1.729 / 54.67 | element 4 |
| 9 | -2.2 | 0.4 | 1.917 / 21.51 | element 5 |
| 10 | -6.95 | 0.06 | air |  |
| 11 | 45.11 | 1.03 | 1.64 / 60.15 | element 6 |
| 12 | -10.04 | 3.5 | air |  |
| 13 | infinity | 0.4 | 1.516 / 64.17 |  |
| 14 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.68 | mm | 0.00672 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.55 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07023628-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.608404). A number
  in the table or the printed value may be misprinted, or it is rounded differently.

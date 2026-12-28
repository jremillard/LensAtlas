# Telephoto lens, 10 elements, 588 mm, f/4.1

- lens: US5610769A/embodiment-1
- source: US5610769A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 588
- f_number: 4.1
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Internal focusing telephoto lens system". It
has 10 elements with spherical surfaces only. The focal length is 588 mm at f/4.1, with a half field
of 2.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.668 | 19.8 | 1.49782 / 82.5 | element 1 |
| 2 | -903.941 | 4.2 | air |  |
| 3 | 211.663 | 18.7 | 1.49782 / 82.5 | element 2 |
| 4 | -554.241 | 3 | air |  |
| 5 | -496.574 | 7.7 | 1.79631 / 40.9 | element 3 |
| 6 | 434.77 | 45.5 | air |  |
| 7 | 165.33 | 5.5 | 1.713 / 53.9 | element 4 |
| 8 | 78.881 | 17.2 | 1.59319 / 67.9 | element 5 |
| 9 | 360.129 | 68.84 | air |  |
| 10 | 8715.646 | 4.3 | 1.77279 / 49.5 | element 6 |
| 11 | 80.539 | 8.4 | air |  |
| 12 | -95.423 | 7 | 1.80518 / 25.4 | element 7 |
| 13 | -47.614 | 4 | 1.7481 / 52.3 | element 8 |
| 14 | -162.956 | 20.09 | air |  |
| 15 | 959.581 | 7.5 | 1.49782 / 82.5 | element 9 |
| 16 | -73.323 | 5 | 1.80458 / 25.5 | element 10 |
| 17 | -94.745 | 207.25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 588 | mm | 2.35 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 207.25 | mm | 0.829 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05610769-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 205.512). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The last thickness is the sum of two printed spaces, 30 to a plane aperture stop and 177.25 from
  there. Use that place for the stop.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d9 = 68.84, 82.77; d14 = 20.09, 6.16.

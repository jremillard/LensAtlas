# Camera lens, 6 elements, 28.6 mm, f/2.86

- lens: US5557473A/embodiment-1
- source: US5557473A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.6
- f_number: 2.86
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide angle lens". It has 6 elements with
spherical surfaces only. The focal length is 28.6 mm at f/2.86, with a half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.716 | 4.1 | 1.62374 / 47.1 | element 1 |
| 2 | 611.391 | 0.2 | air |  |
| 3 | 91.78 | 2 | 1.64 / 60 | element 2 |
| 4 | 14.852 | 19.99 | air |  |
| 5 | infinity | 1.1 | air |  |
| 6 | 27.266 | 8.99 | 1.79668 / 45.4 | element 3 |
| 7 | -66.939 | 1.5 | air |  |
| 8 | infinity | 3.5 | air | stop |
| 9 | -24.961 | 2 | 1.80458 / 25.5 | element 4 |
| 10 | 37.892 | 1.2 | air |  |
| 11 | -48.991 | 2 | 1.713 / 54 | element 5 |
| 12 | -21.07 | 0.1 | air |  |
| 13 | 127.85 | 2.6 | 1.7481 / 52.3 | element 6 |
| 14 | -31.25 | 38.05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.6 | mm | 0.114 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 38.05 | mm | 0.152 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05557473-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.62374 here, 1.623 there.

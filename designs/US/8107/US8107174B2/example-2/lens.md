# Camera lens, 8 elements, 24.4 mm, f/3.59

- lens: US8107174B2/example-2
- source: US8107174B2
- example: Example 2 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.4
- f_number: 3.59
- half_field_deg: 42.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, imaging apparatus, and method
for manufacturing wide-angle lens". It has 8 elements with spherical surfaces only. The focal length
is 24.4 mm at f/3.59, with a half field of 42.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.8751 | 2.8 | 1.603 / 65.47 | element 1 |
| 2 | 74.938 | 0.1 | air |  |
| 3 | 20.093 | 1 | 1.755 / 52.29 | element 2 |
| 4 | 8.3114 | 3.8 | air |  |
| 5 | 42.9059 | 1 | 1.49782 / 82.56 | element 3 |
| 6 | 14.2223 | 4 | air |  |
| 7 | 19.1522 | 3 | 1.71736 / 29.52 | element 4 |
| 8 | -1286.6968 | 1 | air |  |
| 9 | 43.0642 | 5 | 1.49782 / 82.56 | element 5 |
| 10 | -15.7069 | 0.5 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | -13.6078 | 1 | 1.90366 / 31.27 | element 6 |
| 13 | 41.2595 | 0.9 | air |  |
| 14 | -25.4888 | 2 | 1.59319 / 67.87 | element 7 |
| 15 | -11.7946 | 0.1 | air |  |
| 16 | 485.1036 | 3.2 | 1.603 / 65.47 | element 8 |
| 17 | -14.7873 | 37.998 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.4 | mm | 0.0976 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 37.998 | mm | 0.152 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08107174B2-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.

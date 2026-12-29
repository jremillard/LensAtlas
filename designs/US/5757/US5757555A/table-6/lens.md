# Camera lens, 7 elements, 392 mm, f/4.08

- lens: US5757555A/table-6
- source: US5757555A
- example: Table 6 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 4.08
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing type telephoto lens". It has 7
elements with spherical surfaces only. The focal length is 392 mm at f/4.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.9097 | 4 | 1.796681 / 45.37 | element 1 |
| 2 | 124.3145 | 14 | 1.49782 / 82.52 | element 2 |
| 3 | -1110.6798 | 91.9 | air |  |
| 4 | 78.2074 | 2.9 | 1.79631 / 40.9 | element 3 |
| 5 | 57.4916 | 13 | 1.49782 / 82.52 | element 4 |
| 6 | 132.1039 | 66.53923 | air |  |
| 7 | -131.3538 | 5 | 1.69911 / 27.83 | element 5 |
| 8 | -59.0345 | 3 | 1.531721 / 48.97 | element 6 |
| 9 | 82.1713 | 24.72125 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | 201.605 | 5 | 1.49782 / 82.52 | element 7 |
| 12 | -133.4782 | 160.7871 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | the lens table of Table 6 |
| bf | paraxial focus from the last surface of the table |  | 160.7871 | mm | 0.643 | printed | the lens table of Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05757555-6.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 9 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 66.53923, 87.74327; d9 = 24.72125, 3.51721.
- Field: the plots of the patent are labelled up to this height.

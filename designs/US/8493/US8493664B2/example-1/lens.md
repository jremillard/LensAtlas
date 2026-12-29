# Camera lens, 12 elements, 54.9 mm, f/2.88

- lens: US8493664B2/example-1
- source: US8493664B2
- example: Example 1 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 54.9
- f_number: 2.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Close-up lens, imaging apparatus, and method for
focusing close-up lens". It has 12 elements and 2 aspheric surfaces. The focal length is 54.9 mm at
f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.6481 | 1.2235 | 1.834 / 37.17 | element 1 |
| 2 | 23.7149 | 3.0444 | air | asphere |
| 3 | 55.1154 | 2.3 | 1.6779 / 55.43 | element 2 |
| 4 | 154.6254 | 0.0943 | air |  |
| 5 | 50.0781 | 2.7389 | 1.834807 / 42.71 | element 3 |
| 6 | -176.5486 | 2.50446 | air |  |
| 7 | 106.1229 | 1.1868 | 1.51612 / 64.03 | element 4 |
| 8 | 19.4713 | 4.93 | air | asphere |
| 9 | -25.125 | 1.7346 | 1.62004 / 36.3 | element 5 |
| 10 | 37.9551 | 5.8886 | 1.883 / 40.77 | element 6 |
| 11 | -30.3977 | 10.38771 | air |  |
| 12 | infinity | 21.88818 | air | stop |
| 13 | 316.1763 | 2.9215 | 1.49782 / 82.56 | element 7 |
| 14 | -42.6285 | 0.0456 | air |  |
| 15 | 55.182 | 4.3365 | 1.603 / 65.47 | element 8 |
| 16 | -38.7234 | 1.0955 | 1.84666 / 23.78 | element 9 |
| 17 | -139.0482 | 3.51915 | air |  |
| 18 | 155.9225 | 1.0955 | 1.80518 / 25.43 | element 10 |
| 19 | 28.9155 | 1.552 | air |  |
| 20 | 68.4642 | 1.1868 | 1.801 / 34.96 | element 11 |
| 21 | 17.8157 | 5.6603 | 1.84666 / 23.78 | element 12 |
| 22 | 126.0536 | 36.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -6.0082 | 6.4281E-05 | -1.6254E-07 | 6.1166E-10 | -9.1348E-13 |
| 8 | 0.941 | -3.1736E-05 | -1.3458E-07 | 1.7985E-10 | -4.4729E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.9 | mm | 0.22 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 36.33 | mm | 0.145 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08493664-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 2.50446, 6.29642, 13.4; d11 = 10.38771, 6.59575, 0.1; d12 = 21.88818, 11.54539,
  1.64821; d17 = 3.51915, 13.86323, 23.75911.
- Field: the plots of the patent are labelled up to this height.

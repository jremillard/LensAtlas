# Zoom lens, 20 elements, 81.6 to 392 mm

- lens: US20200049962A1/example-1
- source: US20200049962A1
- example: Example 1 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.6 to 392
- f_number: not given
- half_field_deg: 14.8 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "ZOOMING OPTICAL SYSTEM, OPTICAL APPARATUS, AND MANUFACTURING METHOD FOR
THE ZOOMING OPTICAL SYSTEM". It has 20 elements with spherical surfaces only. The focal length is
81.6 to 392 mm, with a half field of 14.8 to 3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 81.6 | not given | 14.8 | 8.225 | 27.059 | 5.388 | 26.684 | 52.7972 |
| 2 | 200 | not given | 6.05 | 45.191 | 15.341 | 17.106 | 11.153 | 68.3268 |
| 3 | 392 | not given | 3.1 | 64.292 | 3.056 | 29.391 | 2.382 | 77.0988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.816 | 2.5 | 1.90265 / 35.7 | element 1 |
| 2 | 92.566 | 10 | 1.49782 / 82.6 | element 2 |
| 3 | -707.416 | 0.1 | air |  |
| 4 | 83.365 | 9.2 | 1.437 / 95 | element 3 |
| 5 | 1420.361 | d5 | air |  |
| 6 | 117.082 | 6.4 | 1.801 / 34.9 | element 4 |
| 7 | -117.044 | 2.2 | 1.49782 / 82.6 | element 5 |
| 8 | 61.183 | 5.81 | air |  |
| 9 | -265.081 | 2 | 1.816 / 46.6 | element 6 |
| 10 | 30.785 | 4.6 | 1.80518 / 25.5 | element 7 |
| 11 | 92.264 | 6.2 | air |  |
| 12 | -56.342 | 2 | 1.83481 / 42.7 | element 8 |
| 13 | 158.965 | d13 | air |  |
| 14 | 112.252 | 4.6 | 1.59319 / 67.9 | element 9 |
| 15 | -78.685 | 0.1 | air |  |
| 16 | 67.612 | 1.8 | 1.90366 / 31.3 | element 10 |
| 17 | 35.499 | 6.4 | 1.59319 / 67.9 | element 11 |
| 18 | -238.177 | d18 | air |  |
| 19 | -58.467 | 1.6 | 1.72916 / 54.6 | element 12 |
| 20 | 38.999 | 3.6 | 1.90265 / 35.7 | element 13 |
| 21 | 146.9 | d21 | air |  |
| 22 | infinity | 2 | air | stop |
| 23 | 124.142 | 3.4 | 1.744 / 44.8 | element 14 |
| 24 | -124.142 | 0.1 | air |  |
| 25 | 26.615 | 6.8 | 1.48749 / 70.3 | element 15 |
| 26 | infinity | 2 | 1.95 / 29.4 | element 16 |
| 27 | 26.437 | 4.8 | 1.51742 / 52.2 | element 17 |
| 28 | infinity | 17.6 | air |  |
| 29 | 176.178 | 6 | 1.64769 / 33.7 | element 18 |
| 30 | -19.703 | 1.6 | 1.603 / 65.4 | element 19 |
| 31 | infinity | 11.27 | air |  |
| 32 | -22.131 | 1.6 | 1.83481 / 42.7 | element 20 |
| 33 | -33.748 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.6 | mm | 0.326 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 392 | mm | 1.57 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20200049962_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.

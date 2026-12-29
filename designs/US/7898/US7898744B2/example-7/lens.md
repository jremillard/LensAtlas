# Camera lens, 14 elements, 57.6 mm, f/2.88

- lens: US7898744B2/example-7
- source: US7898744B2
- example: Example 7 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 57.6
- f_number: 2.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Close-up lens, imaging apparatus, and method for
focusing close-up lens". It has 14 elements and one aspheric surface. The focal length is 57.6 mm at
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
- Stop: surface 13, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.7242 | 1.3446 | 1.834 / 37.17 | element 1 |
| 2 | 25.2586 | 2.95 | air | asphere |
| 3 | 162.499 | 3.2654 | 1.755 / 52.32 | element 2 |
| 4 | -63.3696 | 0.096 | air |  |
| 5 | 37.5818 | 1.5366 | 1.84666 / 23.78 | element 3 |
| 6 | 27.4223 | 3.4574 | 1.883 / 40.77 | element 4 |
| 7 | 269.9034 | 2.26762 | air |  |
| 8 | -204.9659 | 1.1525 | 1.804 / 46.58 | element 5 |
| 9 | 31.9916 | 4.4699 | air |  |
| 10 | -26.4063 | 1.2965 | 1.6393 / 44.89 | element 6 |
| 11 | 38.5096 | 7.4431 | 1.883 / 40.77 | element 7 |
| 12 | -28.3376 | 11.02008 | air |  |
| 13 | infinity | 19.08376 | air | stop |
| 14 | 88.2222 | 3.4574 | 1.43875 / 94.97 | element 8 |
| 15 | -40.8526 | 0.0978 | air |  |
| 16 | 54.7952 | 4.5139 | 1.497 / 81.61 | element 9 |
| 17 | -29.6922 | 1.2485 | 1.84666 / 23.78 | element 10 |
| 18 | -63.2238 | 1.91404 | air |  |
| 19 | -59.1213 | 1.9208 | 1.84666 / 23.78 | element 11 |
| 20 | -32.4933 | 0.5282 | air |  |
| 21 | -45.9203 | 1.3446 | 1.70154 / 41.24 | element 12 |
| 22 | 41.5215 | 2.497 | air |  |
| 23 | -56.782 | 2.8812 | 1.6398 / 34.47 | element 13 |
| 24 | -28.5627 | 1.2485 | air |  |
| 25 | -18.5941 | 1.3446 | 1.64 / 60.09 | element 14 |
| 26 | -26.864 | 36.95 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4911 | 4.7811E-06 | 1.7785E-09 | 3.096E-11 | -7.178E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.6 | mm | 0.23 | printed | the lens table of Example 7 |
| bf | paraxial focus from the last surface of the table |  | 36.95 | mm | 0.148 | printed | the lens table of Example 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07898744-7.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 7: 269.903 here, 268.903 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 38.5703). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The printed back focus is about 1.6 shorter than the one that follows from the printed table.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d7 = 2.26762, 5.23755, 10.56946; d12 = 11.02008, 8.05013, 3.19843; d13 = 19.08376,
  11.23975, 3.5971; d18 = 1.91404, 9.75805, 17.4007.
- Field: the plots of the patent are labelled up to this height.

# Projection lens, 11 elements, 32 mm, f/2.3

- lens: US7215477B2/embodiment-1
- source: US7215477B2
- example: Embodiment 1 in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32
- f_number: 2.3
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image display apparatus
including the zoom lens". It has 11 elements and 4 aspheric surfaces. The focal length is 32 mm at
f/2.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 17.874 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.5276 | 2.2 | 1.603112 / 60.6 | element 1 |
| 2 | 22.20566 | 4.82312 | air |  |
| 3 | 30.30312 | 3.80123 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 17.5 | 9.46981 | air | asphere |
| 5 | -75.96001 | 2.6 | 1.48749 / 70.2 | element 3 |
| 6 | 1208.49547 | 2.57162 | air |  |
| 7 | 77.19455 | 4.35235 | 1.834 / 37.2 | element 4 |
| 8 | -131.562 | 0.92 | air |  |
| 9 | 37.35455 | 1.9 | 1.805181 / 25.4 | element 5 |
| 10 | 25.82421 | 0.67242 | air |  |
| 11 | 26.73313 | 6.26644 | 1.696797 / 55.5 | element 6 |
| 12 | -148.75753 | 27.58552 | air |  |
| 13 | -25.38923 | 1.9 | 1.834 / 37.2 | element 7 |
| 14 | -2398.36883 | 1.25338 | air |  |
| 15 | -248.59224 | 1.9 | 1.805181 / 25.4 | element 8 |
| 16 | 84.32249 | 0.15 | air |  |
| 17 | 42.19698 | 9.89265 | 1.496999 / 81.5 | element 9 |
| 18 | -23.32016 | 0.5816 | air |  |
| 19 | -275.04475 | 4.9182 | 1.52996 / 55.8 | element 10, asphere |
| 20 | -70.43647 | 19.79559 | air | asphere |
| 21 | 49.479 | 4.54606 | 1.696797 / 55.5 | element 11 |
| 22 | 21000 | 1.45 | air |  |
| 23 | infinity | 29.2 | 1.51633 / 64.1 |  |
| 24 | infinity | 9.43898 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -9.7692 | 2.35014E-05 | -7.33003E-08 | 1.93473E-10 | -3.46177E-13 | 2.92512E-16 |
| 4 | -0.410696 | -3.57207E-05 | 6.9429E-08 | -4.78851E-10 | 1.20204E-12 | -1.48676E-15 |
| 19 | 238.36 | -3.13625E-05 | -7.54875E-08 | 1.12226E-10 | -1.35192E-12 | 4.05599E-15 |
| 20 | 11.273 | -1.81511E-05 | -2.83717E-08 | -1.03937E-11 | -1.14346E-13 | 1.24744E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.128 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 9.43898 | mm | 0.0378 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07215477-1.zmx` from the page
  [projectors](https://www.lens-designs.com/projectors) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 8: 0.92 here, 0 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 8.90527). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Field: the plots of the patent are labelled with a full angle of 46 degrees for this focal length,
  the longest one.

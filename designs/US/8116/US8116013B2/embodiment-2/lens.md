# Fisheye lens, 5 elements, 1.803 mm, f/2.4

- lens: US8116013B2/embodiment-2
- source: US8116013B2
- example: Embodiment 2, page 11 of the PDF
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.803
- f_number: 2.4
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Ricoh Company, Ltd. from the patent "Wide-angle lens and image pickup apparatus".
It has 5 elements and 4 aspheric surfaces. The focal length is 1.803 mm at f/2.4, with a half field
of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.365 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.231 | 1 | 1.49154 / 57.8 | element 1, asphere |
| 2 | 3.203 | 3.752 | air | asphere |
| 3 | -161.902 | 1 | 1.53046 / 55.8 | element 2, asphere |
| 4 | 1.866 | 0.765 | air | asphere |
| 5 | 7.24 | 1.805 | 1.834 / 37.2 | element 3 |
| 6 | -3.899 | 0.865 | air |  |
| 7 | 8.247 | 1 | 1.92286 / 18.9 | element 4 |
| 8 | 1.917 | 2.307 | 1.8061 / 40.9 | element 5 |
| 9 | -4.713 | 1.285 | air |  |
| 10 | infinity | 1 | 1.53046 / 55.8 |  |
| 11 | infinity | 0.975 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1050 | 1.14E-04 | 1.35E-07 | 0 | 0 |
| 2 | -1.51 | 2.6E-03 | 5.48E-04 | 6.5E-06 | -9.26E-08 |
| 3 | 0 | -1.96E-02 | -5.19E-04 | 0 | 0 |
| 4 | -1.36 | 3.08E-03 | -8.21E-04 | -6.16E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.803 | mm | 0.00721 | printed | the lens table of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 0.975 | mm | 0.006 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 11 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US08116013-2.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An aspheric term differs between the Zemax file and the patent: surface 1, power 4: 0.000114 here,
  0.000116 there (size only). The printed one is used.
- The Zemax file differs from the patent: index of surface 10: 1.53046 here, 1.53428 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.981727). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The formula printed for the aspheric surfaces starts with A h^2. That would change the focal
  length, and the printed one does not follow then. So the terms are read as A4, A6, A8 and A10
  here, as in the Zemax file.

# Projection lens, 6 elements, 16.699 mm, f/3

- lens: US5870228A/table-6
- source: US5870228A
- example: Table 6 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.699
- f_number: 3
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by U.S. Precision Lens Inc. from the patent "Projection lenses having larger back
focal length to focal length ratios". It has 6 elements and 3 aspheric surfaces. The focal length is
16.699 mm at f/3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1616.6 from surface 1.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: object heights up to 1220.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 292.8219 | 9 | 1.491756 / 57.44 | element 1, asphere |
| 2 | 28.1642 | 120.2437 | air | asphere |
| 3 | -266.8324 | 3 | 1.713 / 53.938853 | element 2 |
| 4 | 33.2578 | 9.5 | 1.688931 / 31.158857 | element 3 |
| 5 | -259.6141 | 53.16168 | air |  |
| 6 | infinity | 42 | air | stop |
| 7 | 519.0042 | 9.5 | 1.487489 / 70.441164 | element 4 |
| 8 | -47.2408 | 3.16 | 1.80518 / 25.43 | element 5 |
| 9 | -131.0132 | 5.87579 | air |  |
| 10 | 72.7138 | 10.13644 | 1.487489 / 70.441164 | element 6 |
| 11 | -56.1142 | 10 | air | asphere |
| 12 | infinity | 102.5 | 1.5168 / 64.17 |  |
| 13 | infinity | 3 | 1.50847 / 61.19 |  |
| 14 | infinity | 1.02121 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4941E-07 | -1.6298E-10 | 9.7911E-14 | 4.6897E-18 | -1.2743E-20 | 2.1836E-24 |
| 2 | -0.9 | 9.2188E-07 | 3.5505E-10 | -3.3822E-13 | 5.5051E-16 | 3.0208E-19 | -1.933E-22 |
| 11 | -1.4 | 1.5012E-06 | -4.0662E-09 | 1.4997E-11 | -7.765E-15 | -5.8554E-17 | 8.224E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.6986 | mm | 0.0668 | printed | the lens table of Table 6 |
| bf | paraxial image from the last surface of the table | object 1616.6 in front of surface 1 | 1.02121 | mm | 0.00835 | printed | the lens table of Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05870228-6.ZMX` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent gives the glasses only by name or code: surface 1 ACRYLIC, surface 3 LAC8, surface 4
  FD8, surface 7 FC5, surface 8 SF6, surface 10 FC5, surface 12 BK7, surface 13 ZK7. The indices and
  Abbe numbers of named glasses are those of the maker's catalog at the d line, from the glass files
  of ZemaxGlass, not from the patent.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 1.11676). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Field: the text prints this height for the screen, which is the object here.

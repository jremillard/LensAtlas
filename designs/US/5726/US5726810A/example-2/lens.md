# Zoom lens, 5 elements, 31 to 57.9 mm, f/6 to 7

- lens: US5726810A/example-2
- source: US5726810A
- example: EXAMPLE, TABLE 2A to 2C in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 31 to 57.9
- f_number: 6 to 7
- wavelength_um: 0.5461
- reading: AI

## Description

A small zoom lens by Kodak for a compact camera, 31 to 57.9 mm at f/6 to f/7. Three groups,
positive, positive and negative; the front and the rear group move together. Each group has one
aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 31 | 6 | 2.8 | 6.612 | 8.81 |
| 2 | 37.725 | 6.25 | 4.496 | 4.914 | 13.13 |
| 3 | 44.45 | 6.5 | 5.746 | 3.664 | 17.29 |
| 4 | 51.175 | 6.75 | 6.712 | 2.699 | 21.38 |
| 5 | 57.9 | 7 | 7.51 | 1.9 | 25.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.955 | 3.9 | 1.587 / 61.08 | element 1, asphere |
| 2 | -41.777 | 0.95 | 1.669 / 36.07 | element 2 |
| 3 | 23.258 | 4.95 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | -6.7 | 1.9 | 1.595 / 31.17 | element 3 |
| 6 | -7.769 | 0.19 | air | asphere |
| 7 | 37.692 | 3.003 | 1.51 / 61.43 | element 4 |
| 8 | -13.4 | d8 | air |  |
| 9 | -10.082 | 1.2 | 1.727 / 54.46 | element 5, asphere |
| 10 | -118.703 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.573E-06 | 7.7117E-07 | -7.0218E-08 | 2.9756E-09 | -5.0403E-11 | -2.724E-13 | 1.9135E-14 | -1.6964E-16 |
| 6 | 0 | 7.157E-05 | 3.8906E-06 | -4.44E-07 | 4.7787E-08 | -2.8556E-09 | 9.5031E-11 | -1.5807E-12 | 9.7372E-15 |
| 9 | -1.001539 | 2.5054E-05 | -2.6217E-06 | 1.543E-07 | -4.8344E-09 | 5.8777E-11 | 3.5118E-13 | -1.568E-14 | 1.1055E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31 | mm | 0.35 | printed | EXAMPLE, TABLE 2A to 2C in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.81 | mm | 0.33 | printed | EXAMPLE, TABLE 2A to 2C in text.md |
| f_2 | focal length | position 2 | 37.725 | mm | 0.35 | printed | EXAMPLE, TABLE 2A to 2C in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 13.13 | mm | 0.33 | printed | EXAMPLE, TABLE 2A to 2C in text.md |
| f_3 | focal length | position 3 | 44.45 | mm | 0.35 | printed | EXAMPLE, TABLE 2A to 2C in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 17.29 | mm | 0.33 | printed | EXAMPLE, TABLE 2A to 2C in text.md |
| f_4 | focal length | position 4 | 51.175 | mm | 0.35 | printed | EXAMPLE, TABLE 2A to 2C in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 21.38 | mm | 0.33 | printed | EXAMPLE, TABLE 2A to 2C in text.md |
| f_5 | focal length | position 5 | 57.9 | mm | 0.35 | printed | EXAMPLE, TABLE 2A to 2C in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 25.6 | mm | 0.33 | printed | EXAMPLE, TABLE 2A to 2C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with three decimals only, for the green e line. That makes the calculated
  focal lengths up to 0.6 % and the image distances up to 0.23 mm longer than printed.
- The patent prints R5 = 7.769. No lens comes out of that. The same lens in Example 1 has -7.587,
  the text calls it a meniscus lens with a hollow front face, and with -7.769 all five focal lengths
  follow. The minus sign was lost.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens for a compact camera, 9 elements, 82 to 195 mm, f/4.6 to 5.7

- lens: US5786944A/embodiment-21
- source: US5786944A
- example: Twenty-first Embodiment, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 195
- f_number: 4.6 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A long zoom lens by Minolta for a camera without a mirror on 35 mm film. 9 elements, 3 aspheric
surfaces. The groups have positive, positive and negative power.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d13 | d19 |
|---|---|---|---|---|---|
| 1 | 82 | 4.6 | 4.305 | 15.081 | 27.6066 |
| 2 | 120 | 5.2 | 18.609 | 7.865 | 44.7841 |
| 3 | 195 | 5.7 | 27.073 | 1 | 83.0641 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.487 | 5.865 | 1.69350 / 50.29 | element 1 |
| 2 | -176.281 | 0.892 | air |  |
| 3 | -195.347 | 1.5 | 1.80518 / 25.43 | element 2 |
| 4 | 102.078 | d4 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | -213.618 | 0.956 | 1.48749 / 70.44 | element 3, asphere |
| 7 | 33.905 | 0.458 | air |  |
| 8 | 22.311 | 1.3 | 1.67339 / 29.25 | element 4 |
| 9 | 27.186 | 4.406 | air |  |
| 10 | 126.75 | 0.664 | 1.68300 / 31.52 | element 5 |
| 11 | 30.344 | 5.794 | 1.51728 / 69.43 | element 6 |
| 12 | -19.071 | 0 | air |  |
| 13 | infinity | d13 | air | flare cutter |
| 14 | 124.678 | 0.966 | 1.80750 / 35.43 | element 7 |
| 15 | 19.012 | 1.979 | air |  |
| 16 | 34.987 | 2.7 | 1.75690 / 29.69 | element 8, asphere |
| 17 | -21.241 | 0.959 | air |  |
| 18 | -15.594 | 0.9 | 1.78831 / 47.32 | element 9 |
| 19 | 212.741 | d19 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -4.6993E-05 | 2.6232E-07 | -1.028E-08 | 1.4261E-10 | -8.87E-13 | 1.0842E-15 | 6.5934E-18 |
| 16 | 0 | -2.6837E-05 | 8.1262E-08 | 3.3315E-09 | -7.9489E-11 | 7.763E-13 | -7.4657E-16 | -9.7514E-19 |
| 19 | 0 | -6.9557E-05 | 5.3709E-07 | -1.6549E-08 | 2.7094E-10 | -1.5055E-12 | 5.274E-16 | -2.3824E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Twenty-first Embodiment in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Twenty-first Embodiment in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Twenty-first Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 176.281 for the radius of surface 2. The minus sign is lost: with it all three
  focal lengths agree with the printed ones to four digits.
- The label of surface 4 is printed as "d4" and the one of d1 as "cl1".
- The patent does not print the distance of the image. The last thickness is calculated: 27.607,
  44.784, 83.064 mm at the 3 positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

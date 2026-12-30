# Zoom lens, 4 elements, 3.69 to 10.5 mm, f/4.1 to 5.78

- lens: US6081385A/embodiment-7
- source: US6081385A
- example: TABLE 7 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 10.5
- f_number: 4.1 to 5.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a digital camera, by Minolta Co., Ltd. from the patent "Optical system design and
production method". It has 4 elements and 5 aspheric surfaces. The focal length is 3.69 to 10.5 mm
at f/4.1 to 5.78. The table gives 3 positions.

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

| position | focal length | F-number | d4 | d9 | d11 |
|---|---|---|---|---|---|
| 1 | 3.69 | 4.1 | 8.563 | 0.8 | 3.391791 |
| 2 | 5.82 | 4.75 | 4.194 | 3.222 | 3.39061 |
| 3 | 10.5 | 5.78 | 0.82 | 8.542 | 3.39008 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.083 | 0.4 | 1.6228 / 56.88 | element 1, asphere |
| 2 | 2.883 | 1.672 | air |  |
| 3 | 5.884 | 3.868 | 1.84666 / 23.82 | element 2, asphere |
| 4 | 7.604 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 2.913 | 3.373 | 1.48749 / 70.44 | element 3 |
| 7 | -5.748 | 0.293 | air |  |
| 8 | -3.92 | 3.182 | 1.84666 / 23.82 | element 4, asphere |
| 9 | -7.845 | d9 | air | asphere |
| 10 | infinity | 4.2 | 1.54426 / 69.6 | low-pass filter |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.4747949E-03 | 1.0618463E-04 | -1.799684E-05 | -1.7184476E-06 | 2.3032385E-07 |
| 3 | 0 | -1.224553E-03 | 6.5385605E-04 | -3.2422344E-04 | 7.1251604E-05 | -4.897481E-06 |
| 4 | 0 | -3.184353E-03 | 2.9369237E-03 | -2.2954183E-03 | 7.6617927E-04 | -8.6999434E-05 |
| 8 | 0 | -8.0434135E-03 | -2.8840712E-03 | 3.4107101E-03 | -2.130469E-03 | 4.6284236E-04 |
| 9 | 0 | 2.2954897E-04 | -3.6331138E-03 | 4.0459861E-03 | -1.933306E-03 | 3.4380873E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE 7 in text.md |
| f_2 | focal length | position 2 | 5.82 | mm | 0.0233 | printed | TABLE 7 in text.md |
| f_3 | focal length | position 3 | 10.5 | mm | 0.042 | printed | TABLE 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the minus signs of the exponents of the aspheric terms ("x 10^7"
  instead of 10^-7). With minus signs the light on the axis comes together at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

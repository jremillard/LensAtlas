# Telephoto lens, 2 elements, 6.79 mm, f/5.6

- lens: US6876500B1/embodiment-2
- source: US6876500B1
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.79
- f_number: 5.6
- half_field_deg: 18.55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fujinon Corporation from the patent "Single focus telescopic lens". It has 2
elements and 4 aspheric surfaces. The focal length is 6.79 mm at f/5.6, with a half field of 18.55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.1 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3457 | 1.2 | 1.49023 / 57.5 | element 1, asphere |
| 2 | 1.5589 | 0.6 | air | asphere |
| 3 | 4.5101 | 0.7 | 1.49023 / 57.5 | element 2, asphere |
| 4 | 4.116 | 3.35 | air | asphere |
| 5 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 6 | infinity | 0.001712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.6664 | 0 | 1.8095E-01 | 0 | -4.5645E-02 | 0 | -8.2493E-04 | 0 |
| 2 | -0.929975 | 0 | 6.3126E-02 | 0 | 1.5779E-01 | 0 | -4.0507E-02 | 0 |
| 3 | -0.49354 | -5.0729E-02 | 5.4714E-02 | -1.5489E-01 | 4.7304E-02 | 6.2181E-02 | 6.1038E-04 | -2.1476E-02 |
| 4 | -13.392 | -6.6929E-02 | 1.4304E-01 | -1.831E-01 | 4.8379E-02 | 4.6011E-02 | -1.8285E-02 | -1.0159E-02 |

| surface | A10 |
|---|---|
| 1 | 4.8394E-03 |
| 2 | 1.7088E-02 |
| 3 | -4.1619E-03 |
| 4 | 2.9977E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.79 | mm | 0.0272 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

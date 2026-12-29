# Projection lens for a television tube, 102.628 mm, F/1.2

- lens: US4682861A/embodiment-3
- source: US4682861A
- example: embodiment 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 102.62781
- f_number: 1.2
- wavelength_um: 0.5461
- reading: AI

## Description

A very fast wide-angle lens for projection television, by Canon. It throws the picture of a bright
one-color tube on a screen. Lenses 1 and 3 are of plastic, 2 and 4 of glass. The last lens stands
against the cooling liquid and the front plate of the tube. The table runs from the screen to the
tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 908.15 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.647 | 11.99 | 1.49375 / 57.4 | asphere |
| 2 | 1098.831 | 61.56 | air |  |
| 3 | 816.601 | 19.43 | 1.60548 / 60.7 |  |
| 4 | -111.921 | 0.12 | air | asphere |
| 5 | 71.218 | 19.82 | 1.49375 / 57.4 |  |
| 6 | 85.199 | 49.68 | air | asphere |
| 7 | -59.534 | 5 | 1.51825 / 64.1 | asphere |
| 8 | infinity | 0.17 | air |  |
| 9 | infinity | 6.1 | 1.44200 / 55.8 | cooling liquid |
| 10 | infinity | 10.9 | 1.54212 / 59.5 | front plate of the tube |
| 11 | 5000 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.777E-04 | 0 | -2.211E-07 | 0 | -4.175E-11 | 0 | 2.75E-15 | 0 | -2.111E-18 |
| 4 | 0 | 0 | 0 | 4.302E-10 | 0 | 1.452E-13 | 0 | 2.258E-17 | 0 | 9.156E-21 |
| 6 | 0 | 0 | -1.4E-06 | 6.216E-07 | 2.759E-10 | -4.016E-10 | -8.725E-13 | 2.401E-13 | -6.806E-17 | -5.141E-17 |
| 7 | 0 | 0 | 0 | -4.078E-09 | 0 | 6.048E-12 | 0 | 2.721E-15 | 0 | 1.242E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.62781 | mm | 1.23 | printed | embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients A to E belong to r to the power 2, 4, 6, 8 and 10, and A' to D' to 3, 5, 7 and 9.
  The equation is a picture in the patent. With this order the printed focal length and a sharp
  image come out.
- Surface 1: the patent prints A = 2.777E-14 and D = 2.750E-13. Only A = 2.777E-04 gives the printed
  focal length (102.63 instead of 106.56), and only D = 2.750E-15 brings the light on the axis
  together (3 wavelengths). The other embodiments have values of this size. So both exponents are
  misprints.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length agrees with the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.

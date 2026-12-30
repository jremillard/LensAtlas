# Camera lens, 7 elements, 1 mm, f/1.21

- lens: US4089591A/example-4
- source: US4089591A
- example: Example 4 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.21
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss Stiftung from the patent "Extremely high speed objective". It has 7
elements and 1 aspheric surface. The focal length is 1 mm at f/1.21, with a half field of 22.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.200386 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.5399 | 0.068682 | 1.6725 | element 1 |
| 2 | 1.00221 | 0.59256 | air |  |
| 3 | 1.36189 | 0.335195 | 1.78705 | element 2 |
| 4 | -4.22752 | 0.00283 | air |  |
| 5 | 0.95494 | 0.400773 | 1.78822 | element 3 |
| 6 | 1.14955 | 0.164177 | air |  |
| 7 | 6.75332 | 0.044204 | 1.58279 | element 4, asphere |
| 8 | 0.66855 | 0.172282 | air |  |
| 9 | -0.7957 | 0.030467 | 1.83037 | element 5 |
| 10 | 0.96306 | 0.20915 | 1.78826 | element 6 |
| 11 | -0.78469 | 0.002747 | air |  |
| 12 | 1.28382 | 0.11143 | 1.7883 | element 7 |
| 13 | -2.34904 | 0.71429 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 |
|---|---|---|
| 7 | -1 | -8.3271291E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.71429 | mm | 0.001 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm belongs in the central space s34.
- Asphere: the table of the lens gives surface 6 as a sphere; the text then gives it an aspheric
  shape P = H²/(2 R4) + c2 H⁴ + c3 H⁶, which is a parabola (K = -1) with higher terms. It is used
  here. Without it the light at the edge of the opening crosses the axis 0.17 to 0.24 in front of
  the focus, with it at most 0.008.
- The index of lens L3 is 1.7822 in the description and 1.78822 in the claim. The claim is right:
  with it the focal length and the image distance agree to five digits.
- The table was read by an AI from the text of the patent and traced before it was taken.

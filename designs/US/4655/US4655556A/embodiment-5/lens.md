# Single lens for optical discs, NA 0.45, index 1.90

- lens: US4655556A/embodiment-5
- source: US4655556A
- example: Embodiment 5, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.45
- wavelength_um: 0.8
- reading: AI

## Description

A lens of one element for reading video and audio discs, by Olympus. Only one of its two surfaces is
aspheric. It focuses parallel laser light through the clear cover layer of the disc. All lengths are
for a focal length of 1; the real lens has 4 to 5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface. The lengths are for a focal length of 1. Multiply
  by 4.6 for a cover layer of 1.2 mm.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.9.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.775 | 0.2826 | 1.89502 |  |
| 2 | 4.7846 | 0.66288 | air | asphere |
| 3 | infinity | 0.2609 | 1.58 | cover layer of the disc |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -39.1393 | 2.887E-01 | -1.9998E-01 | 3.5833E-01 | -6.5269E-01 | 1.8261E-02 | 2.1333E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 5, in text.md |
| bf | paraxial image behind the last surface |  | 0.2609 | mm | 0.002 | printed | Embodiment 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is printed 39.1393. With this sign the light does not come together at all;
  with -39.1393 the path difference is below 0.1 wavelengths. The same is true for the embodiments 2
  to 6 of this patent, only the sign of embodiment 1 is right.
- The text gives the index 1.58 for the cover layer and a numerical aperture of 0.4 to 0.5. 0.45 is
  used here.
- The table was read by an AI from the text of the patent and traced before it was taken.

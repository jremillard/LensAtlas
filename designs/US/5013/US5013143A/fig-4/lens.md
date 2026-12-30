# Single plastic lens for optical discs, 4.5 mm, NA 0.45

- lens: US5013143A/fig-4
- source: US5013143A
- example: FIG. 4, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- numerical_aperture: 0.446
- wavelength_um: 0.78
- reading: AI

## Description

An acrylic lens of one element for reading compact discs, by Combined Optical Industries. Both
surfaces are aspheric. It focuses parallel laser light through the clear cover layer of the disc.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.67.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.5 | 3 | 1.4848 | asphere |
| 2 | -4.17071 | 2.46642 | air | asphere |
| 3 | infinity | 1.2 | 1.55 | cover layer of the disc |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.56218 | 3.39588E-05 | -1.26846E-06 | -9.70149E-08 | -1.72746E-08 |
| 2 | -7.02993 | 2.94112E-03 | -3.35664E-04 | 2.96989E-05 | -1.39549E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image behind the last surface |  | 1.2 | mm | 0.01 | printed | working distance 2.46642 mm, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms A8 and A10 are printed -9.70149e-6 and -1.72746e-6. Both are misprints for e-8: with e-8
  the light comes together within 0.0002 wavelengths, with e-6 only within 2. The lens of FIG. 3 has
  the same misprint in A8.
- The printed back focal length of 3.32996 mm does not fit. The printed working distance of 2.46642
  mm together with a cover layer of 1.2 mm and the printed index 1.55 puts the focus exactly on the
  back of the layer. The text speaks of 1.3 mm.
- The patent prints P, which is 1 + K. The back radius is printed without a sign; the lens bulges on
  both sides, so it is negative here, and so are the printed terms B4 to B10.
- The table was read by an AI from the text of the patent and traced before it was taken.

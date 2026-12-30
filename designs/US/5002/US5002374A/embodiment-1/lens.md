# Lens between laser diode and glass fiber, 2.3 mm, NA 0.56

- lens: US5002374A/embodiment-1
- source: US5002374A
- example: Embodiment 1, in text.md
- type: relay lens
- elements: 2
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- focal_length_mm: 2.3
- numerical_aperture: 0.559731
- wavelength_um: 1.31
- reading: AI

## Description

A single pressed glass lens that brings the light of a laser diode (1310 nm) into a glass fiber, by
Ishibai. It catches the wide cone of the diode through its window and makes a narrow one for the
fiber.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The table is turned round: light comes from the fiber side, 14.1 mm away, and is focused on the
  diode behind its window. All radii have the other sign. The remarks have the surface numbers of
  the patent.

## System

- Object at a distance of 14.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.559731. It is the one at the diode.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.00525 | 2.5 | 1.706903 | surface 2 in the patent, asphere |
| 2 | -2.32193 | 1.75 | air | surface 1 in the patent, asphere |
| 3 | infinity | 0.25 | 1.47 | window of the laser |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -1.743257 | -2.63237E-04 | -5.4485E-04 |
| 2 | -5.849422 | -1.76203E-03 | -1.82921E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3 | mm | 0.0092 | printed | Embodiment 1, in text.md |
| bf | paraxial image behind the last surface |  | 0.25 | mm | 0.005 | printed | text.md: thickness of the cover glass |
| na_fiber | numerical aperture on the side of the fiber for a numerical aperture of 0.559731 on the side of the diode | real rays | 0.118935 |  | 0.001 | printed | Embodiment 1, in text.md: NAI |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The gap between lens and window is not printed. 1.75 mm puts the focus exactly behind the window.
- A real ray with the printed numerical aperture 0.1189 at the fiber has 0.560 at the diode, as
  printed.
- Embodiment 2 is left out: E1 and F1 are printed as the same number, one of them is a copy, and the
  lens is not sharp.
- F2 is printed 0.5448-5E-3 and read as 0.54485E-3.
- Ray trace: the light on the axis comes together with a path difference of 0.01 wavelengths up to a
  numerical aperture of 0.559731, so the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.

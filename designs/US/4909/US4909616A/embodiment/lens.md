# Collimator and plastic lens for optical discs, NA 0.5, for one laser wavelength jump

- lens: US4909616A/embodiment
- source: US4909616A
- example: Embodiment, in text.md
- type: optical disc lens or collimator
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.501
- numerical_aperture: 0.5
- wavelength_um: 0.83
- reading: AI

## Description

The whole light path of an optical disc player, by Konishiroku (Konica): from the laser through its
window, a collimator of three plus two cemented lenses and a single plastic lens with two aspheres
to the disc. When the laser jumps to another wavelength, the plastic lens alone would lose its
focus. The collimator is built so that it cancels this. From the patent "Optical system for
recording and reproducing an optical information medium".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at about 830 nm, the wavelength of the laser. The Abbe numbers
  in the remarks are for the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6.5012 from surface 1.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Numerical aperture at the object 0.2505.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.50974 | Abbe number 64.1 at the d line |
| 2 | infinity | 2 | air |  |
| 3 | -21.00203 | 1.5 | 1.76030 | Abbe number 49.6 at the d line |
| 4 | -7.07861 | 0.2 | air |  |
| 5 | 22.86752 | 1 | 1.78268 | Abbe number 25.4 at the d line |
| 6 | 4.95156 | 2.8 | 1.76030 | Abbe number 49.6 at the d line |
| 7 | -16.85726 | 2.1183 | air |  |
| 8 | -11.95837 | 1 | 1.78268 | Abbe number 25.4 at the d line |
| 9 | 4.95005 | 2.3 | 1.76030 | Abbe number 49.6 at the d line |
| 10 | -47.75759 | 10 | air |  |
| 11 | 2.76 | 3.1 | 1.48491 | Abbe number 55.0 at the d line, asphere |
| 12 | -6.66 | 1 | air | asphere |
| 13 | infinity | 1.2 | 1.50974 | Abbe number 64.1 at the d line |
| 14 | infinity | 1.060103 | air |  |

The number in the material column is the index at the wavelength of the laser.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.71592 | 1.0355E-03 | -3.2119E-05 | -1.4308E-06 | -4.1876E-07 |
| 12 | -24.44 | -8.1581E-04 | 2.8932E-05 | -8.6505E-08 | 5.8929E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.501 |  | 0.002 | printed | head of the table |
| f_collimator | focal length of the collimator, surfaces 3 to 10 |  | 9 | mm | 0.02 | printed | head of the table |
| f_objective | focal length of the disc lens, surfaces 11 and 12 |  | 4.509 | mm | 0.01 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance from the laser to its window is not printed. It is calculated so that the light
  between the collimator and the disc lens is parallel, as the text says.
- The aperture is the numerical aperture of 0.5 at the disc, from the text, times the magnification.
- The focus lies 1.06 mm behind the cover of the disc. In a player the disc is that much farther
  away, so the space of 1.0 mm in front of the cover is 2.06 mm. This changes nothing in the
  picture, because the light passes the cover at the same angles.
- The path difference on the axis is far below one wave, so all aspheric terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.

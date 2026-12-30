# Plastic projection lens for a head-worn display, 21.6 mm, f/2.16

- lens: US8511827B2/figure-10
- source: US8511827B2
- example: Table 4, FIG. 10 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.6
- f_number: 2.16
- half_field_deg: 27.5
- wavelength_um: 0.55
- reading: AI

## Description

Light plastic lens that projects the picture of a small mirror display in a projector worn on the
head. By The Arizona Board of Regents on behalf of the University of Arizona, from the patent
"Head-mounted projection display using reflective microdisplays". Five plastic lenses, one of them
with a diffractive surface that corrects the color. Telecentric toward the display, with 30.5 mm of
space for a beam splitter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 550 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ + C12
  r¹⁰ in mm at the design wavelength of 0.55 um, first order. At another wavelength λ the path is φ
  λ / 0.55 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.31648697 | 2 | 1.4927 | acrylic (Plexiglas), element 1 |
| 2 | 11.67695001 | 1.31979 | air | asphere |
| 3 | 29.18891338 | 2.71793 | 1.5941 | polystyrene (Styron), element 2 |
| 4 | -53.75253258 | 3.106908 | air |  |
| 5 | infinity | 6.769705 | air | stop |
| 6 | -9.34878697 | 2.5 | 1.5941 | polystyrene (Styron), element 3, asphere |
| 7 | -109.22569406 | 0.2 | air |  |
| 8 | -93.99209709 | 7.088732 | 1.5322 | cyclic olefin polymer (Zeonex), element 4 |
| 9 | -14.3404822 | 0.1 | air |  |
| 10 | 36.51968881 | 8.196935 | 1.5322 | cyclic olefin polymer (Zeonex), diffractive surface, element 5, asphere, diffractive |
| 11 | -22.22836849 | 30.5 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.19517273 | -9.1739853E-05 | -6.00685014E-06 | 2.6796013E-07 | -9.29841239E-09 | 1.54727549E-10 | -1.16675172E-12 |
| 6 | 0.28773976 | 1.55078027E-04 | 1.60075455E-06 | -1.10443177E-07 | 4.67064799E-09 | -8.56490951E-11 | 6.81530567E-13 |
| 10 | -17.3713081 | 1.87808847E-07 | -1.36998214E-07 | 7.55859302E-10 | -2.04509691E-12 | 2.2670268E-15 | -1.5458502E-19 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 10 | -0.001066535 | 4.09441e-06 | -4.170217e-08 | 2.365593e-10 | -6.595796e-13 | 7.293178e-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 550 nm | 21.6 | mm | 0.03 | printed | Table 4, FIG. 10 in text.md |
| bf | back focus | at 550 nm | 30.5 | mm | 0.06 | printed | Table 4, FIG. 10 in text.md |
| fL1 | focal length of the first lens | alone in air | -30.7667 | mm | 0.15 | printed | Table 4, FIG. 10 in text.md |
| fL3 | focal length of the third lens | alone in air | -17.4872 | mm | 0.15 | printed | Table 4, FIG. 10 in text.md |
| fL4 | focal length of the fourth lens | alone in air | 30.9696 | mm | 0.15 | printed | Table 4, FIG. 10 in text.md |
| fL5 | focal length of the fifth lens with the diffractive surface | alone in air | 25.9775 | mm | 0.05 | printed | Table 4, FIG. 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices of the three plastics at 486.1, 589 and 656.3 nm with three
  decimals: acrylic 1.497, 1.491, 1.489; polystyrene 1.604, 1.590, 1.585; cyclic olefin polymer
  1.537, 1.530, 1.527. The table gives the values at 550 nm, the design wavelength of the
  diffractive surface, calculated from them.
- The text does not say on which surface the diffractive structure lies in this lens; for the step
  before it names the left face of the last lens. On surface 10, with the printed coefficients as
  path in mm, f = 21.607 and the back focus 30.527 follow (printed 21.6 and 30.5), and the focal
  length of the last lens (printed 25.9775, calculated 25.968). Any other choice misses. The printed
  diffraction order 2 is already contained in the coefficients.
- Beams of 9.5 mm at 0, 14, 20 and 27.5 degrees meet within 0.011 mm (rms) at 550 nm.
- Printed as well: exit pupil 160.57 mm in front of the image side, largest distortion 4 percent as
  the design target.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Three-group compact camera zoom with gradient glass, 38.9-133 mm, embodiment 4

- lens: US5973849A/embodiment-4
- source: US5973849A
- example: Embodiment 4
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens for a compact camera. The first two lenses are single lenses of a glass whose
index changes with the distance from the axis. This saves lenses that would otherwise be needed
against color errors. From Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Field: image heights up to 21.6.
- Wavelengths: 0.5876, 0.6563 and 0.4861 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 38.9 | 3.6 | 4.902 | 20.034 | 6.5166 |
| 2 | 75.5 | 5.93 | 17.32 | 9.26 | 32.0068 |
| 3 | 133 | 9.24 | 25.192 | 3.229 | 69.7998 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.214 | 6 | gradient 1 | asphere |
| 2 | 182.059 | d2 | air | asphere |
| 3 | -38.891 | 13.766 | gradient 2 | asphere |
| 4 | -14.094 | d4 | air | asphere |
| 5 | -41.554 | 4.3 | 1.58340/30.23 | asphere |
| 6 | -21.599 | 3.1 | air | asphere |
| 7 | -13.226 | 1.2 | 1.61800/63.39 |  |
| 8 | 208.332 | d8 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.6592E-06 | -8.9214E-09 | -9.6609E-11 | 9.998E-15 | 3.6852E-16 | 0 | 0 |
| 2 | 0 | -6.7805E-06 | -1.5083E-08 | -2.0319E-11 | 7.1035E-14 | 1.1265E-16 | 0 | 0 |
| 3 | 0 | -4.9905E-05 | 4.5911E-08 | -5.6389E-09 | 1.1205E-10 | -3.6621E-13 | 0 | 0 |
| 4 | 0 | -7.7066E-06 | -7.3209E-08 | -4.2058E-09 | 1.4064E-11 | 4.6336E-13 | 0 | 0 |
| 5 | 0 | 2.1158E-05 | -6.308E-07 | 1.0295E-08 | -2.2328E-11 | -4.3167E-13 | 1.3292E-15 | 3.8291E-18 |
| 6 | 0 | -1.7555E-05 | -5.3307E-07 | 5.6899E-09 | -3.2546E-11 | 3.0347E-13 | -3.2467E-15 | 8.859E-18 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 6.9828574E-04 | 1.3376069E-06 | 2.9596931E-09 | -4.4988106E-12 |
| 1 | 0.6563 | 1.76781 | 6.9062697E-04 | 1.3470755E-06 | 2.7360468E-09 | -4.0896304E-12 |
| 1 | 0.4861 | 1.78333 | 7.1657136E-04 | 1.2800868E-06 | 3.8099888E-09 | -6.3554923E-12 |
| 2 | 0.5876 | 1.7725 | 5.9657688E-04 | 4.6736053E-06 | 3.3323203E-08 | 7.2129725E-10 |
| 2 | 0.6563 | 1.76781 | 5.8733003E-04 | 4.6292227E-06 | 3.2388897E-08 | 7.1484902E-10 |
| 2 | 0.4861 | 1.78333 | 6.1738625E-04 | 5.0191017E-06 | 2.6747748E-08 | 8.4886287E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | heading of the table |
| f_2 | focal length | position 2 | 75.5 | mm | 0.302 | printed | heading of the table |
| f_3 | focal length | position 3 | 133 | mm | 0.532 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

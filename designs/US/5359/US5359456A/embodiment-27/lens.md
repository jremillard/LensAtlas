# Endoscope objective with gradient glass, f = 1, embodiment 27

- lens: US5359456A/embodiment-27
- source: US5359456A
- example: Embodiment 27
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.458
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. A lens of gradient glass behind the stop has strong power
of its own, so few lenses are needed and the field is flat. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 15.3374 from surface 1.
- Stop: surface 3.
- F-number 2.458 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.9202.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.409 | 1.51633/64.15 |  |
| 2 | 0.8584 | 0.6281 | air |  |
| 3 | infinity | 0.1633 | air | stop |
| 4 | -3.9373 | 2.9962 | gradient 1 |  |
| 5 | -2.6541 | 1.4374 | gradient 2 |  |
| 6 | -3.9683 | 0.342858 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.58913 | -1.9338E-01 | -1.0122E-05 |
| 1 | 0.4861 | 1.596 | -1.9621E-01 | -1.0122E-05 |
| 1 | 0.6563 | 1.58618 | -1.9217E-01 | -1.0122E-05 |
| 2 | 0.5876 | 1.6 | 5.494E-02 | -9.9324E-07 |
| 2 | 0.4861 | 1.6105 | 6.2152E-02 | -9.9324E-07 |
| 2 | 0.6563 | 1.5955 | 5.1849E-02 | -9.9324E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 27 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In most embodiments of this patent the image lies on the flat last surface. Here it is a little
  behind the last surface, and the distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

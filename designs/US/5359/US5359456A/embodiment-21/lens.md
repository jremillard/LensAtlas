# Endoscope objective with gradient glass, f = 1, embodiment 21

- lens: US5359456A/embodiment-21
- source: US5359456A
- example: Embodiment 21
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.516
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. Lenses of gradient glass behind the stop correct the color
of the edge of the picture. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 14.9302 from surface 1.
- Stop: surface 3.
- F-number 2.516 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.8958.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3981 | gradient 1 |  |
| 2 | 1.369 | 0.4456 | air |  |
| 3 | infinity | 0.3367 | air | stop |
| 4 | -6.0264 | 2.8546 | gradient 2 |  |
| 5 | -2.8839 | 1.6783 | gradient 3 |  |
| 6 | infinity | 0.04389828 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -3.5603E-02 | 1.2097E-03 | -6.8733E-03 |
| 1 | 0.4861 | 1.71633 | -3.8609E-02 | 1.2379E-03 | -7.3544E-03 |
| 1 | 0.6563 | 1.693 | -3.4315E-02 | 1.1976E-03 | -6.6671E-03 |
| 2 | 0.5876 | 1.8 | -2.0254E-01 | 2.5698E-03 | -7.3117E-04 |
| 2 | 0.4861 | 1.8112 | -2.0548E-01 | 2.6215E-03 | -7.4823E-04 |
| 2 | 0.6563 | 1.7952 | -2.0128E-01 | 2.5476E-03 | -7.2387E-04 |
| 3 | 0.5876 | 1.6 | 4.4195E-02 | -8.0293E-03 | 2.672E-04 |
| 3 | 0.4861 | 1.6105 | 5.4162E-02 | -9.6938E-03 | 3.9594E-04 |
| 3 | 0.6563 | 1.5955 | 3.9923E-02 | -7.316E-03 | 2.1203E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In most embodiments of this patent the image lies on the flat last surface. Here it is a little
  behind the last surface, and the distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

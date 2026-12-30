# Endoscope objective with gradient glass, f = 1, embodiment 14

- lens: US5359456A/embodiment-14
- source: US5359456A
- example: Embodiment 14
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.501
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. The image lies on the flat last surface, where an image
guide or a sensor can be cemented on. A lens of gradient glass is in the front group, before the
stop, and takes away the color of the edge of the picture. The image has to come out on the last
surface, which is a sharp test of the gradient. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 14.8108 from surface 1.
- Stop: surface 3.
- F-number 2.501 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.8866.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: at the last surface, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.395 | gradient 1 |  |
| 2 | 1.2976 | 0.4454 | air |  |
| 3 | infinity | 0.3348 | air | stop |
| 4 | -6.0247 | 2.8325 | gradient 2 |  |
| 5 | -2.8686 | 1.6513 | gradient 3 |  |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -2.4229E-02 | 1.2503E-03 | -7.2126E-03 |
| 1 | 0.4861 | 1.6084 | -2.633E-02 | 1.2795E-03 | -7.7175E-03 |
| 1 | 0.6563 | 1.5964 | -2.3329E-02 | 1.2378E-03 | -6.9963E-03 |
| 2 | 0.5876 | 1.8 | -2.0622E-01 | 2.5537E-03 | -7.6726E-04 |
| 2 | 0.4861 | 1.8112 | -2.0921E-01 | 2.6052E-03 | -7.8516E-04 |
| 2 | 0.6563 | 1.7952 | -2.0494E-01 | 2.5317E-03 | -7.596E-04 |
| 3 | 0.5876 | 1.6 | 4.4309E-02 | -8.6881E-03 | 2.804E-04 |
| 3 | 0.4861 | 1.6105 | 5.4232E-02 | -1.0489E-02 | 4.1549E-04 |
| 3 | 0.6563 | 1.5955 | 4.0018E-02 | -7.9162E-03 | 2.225E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N2 of the third gradient at 486.13 nm as -0.10489 x 10^-2. The printed Abbe
  number 3.3767 of this term and the values at the other two wavelengths need -0.10489 x 10^-1,
  which is used here.
- The printed value 43.811 for the dispersion of N1 of the second gradient does not agree with the
  three printed values of N1 (they give 48.3). One digit is wrong somewhere. The d line and the
  focal length are not touched by it.
- The patent does not print the image distance. The paraxial image falls on the flat last surface
  (within 0.01 mm), so that surface is taken as the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

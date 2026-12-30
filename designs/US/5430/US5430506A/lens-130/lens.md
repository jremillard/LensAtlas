# Eye examination lens of 79 diopters, base for adapter lenses

- lens: US5430506A/lens-130
- source: US5430506A
- example: Lens 130, text for FIG. 21, in text.md
- type: indirect ophthalmoscopy lens
- elements: 1
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.63
- wavelength_um: 0.5876
- reading: AI

## Description

An eye doctor holds this lens in front of the patient's eye. It makes a picture of the retina in the
air, and the doctor looks at that picture with a slit-lamp microscope. It also has to image the
pupil of the eye onto the pupil of the microscope. One lens with two aspheric surfaces. The patent
adds small lenses to it to change its power. From the patent "Indirect ophthalmoscopy lens for use
with slit lamp biomicroscope" by Donald A. Volk.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent gives one index for each material, without its dispersion.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.82 | 9.41 | 1.734 | surface 146, asphere |
| 2 | -14.39 | 9.952292 | air | surface 144, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -6.8644 |
| 2 | -1.625625 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 12.63 | mm | 0.0505 | printed | text for FIG. 24, printed as a power of 79.2 diopters |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the light from one point of a healthy, relaxed eye leaves the eye as a parallel beam, so
  the object is at infinity.
- The patent gives the eccentricity e of each surface. The conic constant is minus its square.
- Stop: the pupil of the eye. The patent does not give its distance for this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Strong eye examination lens, one lens with index 1.734

- lens: US5430506A/figure-11
- source: US5430506A
- example: Text for FIG. 10 to 12, in text.md
- type: indirect ophthalmoscopy lens
- elements: 1
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.1
- wavelength_um: 0.5876
- reading: AI

## Description

An eye doctor holds this lens in front of the patient's eye. It makes a picture of the retina in the
air, and the doctor looks at that picture with a slit-lamp microscope. It also has to image the
pupil of the eye onto the pupil of the microscope. One lens with two aspheric surfaces. From the
patent "Indirect ophthalmoscopy lens for use with slit lamp biomicroscope" by Donald A. Volk.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent gives one index for each material, without its dispersion.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 5.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.91 | air | stop, pupil of the eye |
| 2 | 15.48 | 10.5 | 1.734 | side of the eye, asphere |
| 3 | -8.365 | 6.482562 | air | side of the microscope, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -30.769209 |
| 3 | -1.15627 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 9.1 | mm | 0.0364 | printed | text for FIG. 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lens diameter 24 mm. The text gives the power as approximately 110 diopters, with 9.1 mm focal
  length.
- Object: the light from one point of a healthy, relaxed eye leaves the eye as a parallel beam, so
  the object is at infinity.
- The patent gives the eccentricity e of each surface. The conic constant is minus its square.
- Stop: the pupil of the eye. The table gives its distance from the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

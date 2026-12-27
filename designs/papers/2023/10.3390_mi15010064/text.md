# Optical Simulation Design of a Short Lens Length with a Curved Image Plane and Relative Illumination Analysis

Wen-Shing Sun, Chuen-Lin Tien, Yi-Hong Liu, Guan-Er Huang, Ying-Shun Hsu, Yi-Lun Su.
Micromachines 15(1), 64, published 2023-12-28, [doi.org/10.3390/mi15010064](https://doi.org/10.3390/mi15010064).
Copyright the authors, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Changes: converted from the web page to Markdown. Figures are left out, equations have lost their
layout, and a power of ten such as 10^−1 can look like 10^ −1.

## Abstract

This study proposes a three-lens design with a short lens length and explores the curved imaging plane and performs a relative illumination analysis. There are two ways to reduce the lens length: shortening the back focal and lens group lengths. We derived the relevant parameter relationships of three lenses using the first-order geometric optics theory. The optical lens length can be controlled within 2 mm. The shorter the lens length, the larger the angle of the chief ray in the image space, resulting in an increase in the field curvature and astigmatism. Third-order Seidel aberrations can be effectively reduced by a curved image plane. We also derived the equations for relative illuminance, solid angle, surface transmittance, and internal transmittance for the short three-lens design. The optical lens design uses a curved image plane to shorten the distance from the off-axis beam image space to the image plane and reduce the incident angle of the chief ray on the image plane. The formula and design results verified by Code V software (version 11.2) show that both the solid angle and relative contrast of the lens can be increased. For the proposed three-lens design with a short lens length, the semi-field angle is 32°, F/# is 2.7, the effective focal length is 1.984 mm, the image plane area is 2.16 mm × 1.22 mm, and the curvature radius of the concave image plane is 3.726 mm. Moroever, the MTF (100 lp/mm) is larger than 52%, the lateral color aberration is less than 2.12 μm, the optical distortion is less than 2.00%, and the relative illumination is greater than 68%.

Keywords: optical design, curved image plane, relative illumination, Seidel aberration, Code V software

## 1. Introduction

In recent years, more and more research has focused on the advantages of curved sensors, which can reduce the required lens length and improve the image quality compared to planar sensors. The effects of a curved sensor based on the Seidel aberration theory were analyzed, and a new way to design an optical system with a curved sensor was proposed [1]. Gaschet et al. showed the entire process to create curved sensor-based optical systems and their possibilities, and discussed how the curved focal plane shape was related to the imaged scenes and optical parameters [2]. For instance, changing the primary detection surface from a flat to a curved surface within an optical system and accurately matching the applied CCD shape to the contours of the curved focal plane significantly increased the amount of transmittable light at various wavelengths through the system. Swain [3] revealed the application of curved detectors in astronomical telescopes and believed that curved focal plane detection would improve the optical performance of reflecting telescopes, achieving higher image sensitivity, lower optical aberrations, a wider field of view, and greater versatility and simplicity. The optical design requires fewer optical surfaces. Rim [4] reported using a ball lens with a spherically curved image plane and a curvature radius of 5.87 mm. Their analysis showed that the curved image provided a large degree of freedom in the design of a camera system, helped reduce the fundamental aberrations, and provided a better resolution and brightness. Iwert [5] demonstrated important developments in the field of curved surface detectors and proposed an application design for a large-sized (90 mm square) concave spherical surface detector with a radius of curvature of 250 to 500 mm.

Dumas [6] designed a 10 mm × 10 mm curved focal plane detector with a concave surface curvature radius of 40 mm. He showed that the curved focal plane had better contrast and relative illumination properties than a planar focal plane. Itonaga et al. [7] also developed a curved CMOS image sensor. They found the central sensitivity and marginal sensitivity of the curved focal plane to be 1.4 and 2 times that of the planar focal plane sensor, respectively. Reshidko [8] discussed the benefit of using curved imaging surface lenses in a miniature mobile camera, demonstrating that the curved sensor technology allowed for optically faster lens solutions. Chen [9] proposed a patent for a curved focal plane design, which incorporated three aspheric lenses and a curved focal plane with a concave surface with a curvature radius of 1.364 mm, for the implementation of a 0.92 megapixel lens. The lens length was 1.95 mm, F/# = 1.6, entrance pupil aperture D = 0.75 mm, with a lens focal length of f = 1.2 mm. Guenter et al. [10] obtained a patent for 13 different curved focal plane designs while working for Microsoft in 2016. From two to four lenses, the minimum lens length was 9.76 mm, the radius of curvature of the bent sensor was 3.623 mm, and the diameter was 3.586 mm. Gaschet et al. [11] described the benefits of incorporating curvature and tunable curvature into an existing fish-eye lens. They fabricated a surface sensor, 37 mm × 30 mm in size, with a sensor curvature radius of 150 mm. In 2019, Gaschet et al. [2] further developed curved image sensor systems. They proposed two curved image surface lens designs: one using a CMOS sensor with a fully convex surface curvature radius of 280 mm, a wide angle with a full-field of 180°, and an aperture size of F/4; the other one used a 1.3 megapixel 1/1.8” concave CMOS sensor, with the following lens specifications: an aperture size of F/2.6 and full-field angle of 40°. The optical design included six lenses, with a lens length from the vertex of the first plane to the image surface of 10 mm. They also investigated the effects of any potential defects of a curved sensor on the optical system. The tolerance process of curved sensors and their inclusion in optical designs were demonstrated. The effects of a curved sensor based on the Seidel aberration theory were analyzed, and a new path to design an optical system with a curved sensor was proposed [12].

This study proposes a three-lens design with a short lens length and curved image plane. To achieve such a short lens length, the lens group and back focal lengths of the lens system must be reduced. Moreover, the equations for relative illuminance, solid angle, surface transmittance, and internal transmittance used for the short three-lens design are presented in this work. The lens group length of the proposed optical system from the first surface to the last surface can be shortened, resulting in a lens length of 2 mm. The achievable target specifications for designing three lenses with ultra-short lens lengths are as follows. The half field angle within the lens is 32°, the radius of curvature of the concave image plane is 3.726 mm, and the relative illumination can be increased to 68%.

## 2. Methodology

### 2.1. Lens Length Definition

The lens length was defined as the distance from the vertex of the first surface of the lens to the image plane. Figure 1 illustrates the definition of the lens length when the object is at infinity and the lens is placed in the air. Here, P and P’ indicate the first and the second principal points, respectively; V and V’ are the vertex points of the first and last surfaces of the lens; F’ is the image focal point; and θ is the half field angle. The effective focal length (EFL) is the distance between P’ and F’, back focal length (BFL) is the distance from V’ to F’, and δ’ is the distance from V′ to P′. The relationship between BFL, EFL, and δ’ is as follows:

| BFL=EFL + δ’ | (1) |
|---|---|

#### Figure 1.

Definition of the lens length.

When describing an optical system, a sign convention was used to distinguish the relative relationship. In this case, the direction to the left was negative and the direction to the right was positive, so δ′ was negative; BFL and EFL were both positive. Furthermore, the up direction was positive and the down direction was negative, so h’ (image height) was negative. The angle sign was positive in the clockwise direction from the ray trace to the optical axis, and negative in the counterclockwise direction from the ray trace to the optical axis, so θ was negative. The relationship between θ, h’, and EFL was EFL = h′/tanθ [13].

The lens length was the length of VF′, which meant VV′ (lens group length) plus V′F′ (BFL). The lens length value can reduce the BFL and lens group length; then, the lens length can be decreased. To reduce the BFL, the negative length of δ′ can be increased. If the lens group length needs to be decreased, the number of lens elements must be reduced. A single lens cannot correct chromatic aberrations, while a two-element lens group can correct chromatic aberrations but cannot correct large-angle aberrations. Considering 7 kinds of Seidel aberrations, and that 3-lens design has 8 degrees of freedom, which can correct 7 kinds of aberrations with a fixed-lens focal length, we chose an optical design of 3 lenses for a 1/2 viewing angle of 32° and an F # of 2.7. The thickness of the three lenses and the spacing between the lenses should be small, and aspherical lenses should be used to increase the quality of the lenses.

### 2.2. First-Order Lens Design

#### 2.2.1. First-Order Design of a Single Lens

The optical design for different parameters of a single lens is shown in Figure 2. C1 and C2 indicate the curvatures of the first and second lens surfaces, k1 and k2 are the powers of the first and second lens surfaces, and F and F’ are the object and image focal points, respectively. The refractive index of the lens is n and t stands for the center thickness of the lens, while the front focal length (FFL) is the distance from the vertex of the first surface of the lens to F. The object focal length (f) is the distance from the first principal point, P, to F, and δ is the distance from the vertex of the first surface of the lens to P.

Figure 2.

Design parameters for a single lens.

As shown in Figure 2, we set k1 = (n − 1)C1, k2 = (1 − n)C2, and k is the power of the lens; then:

| k=k1k2−tnk1k2, | (2) |
|---|---|

where EFL, BFL, and δ′ are formulated as follows:

| EFL=1k, | (3) |
|---|---|

| BFL=(1-tnk1)k, | (4) |
|---|---|

| δ’=BFL−EFL=−tnk1k, | (5) |
|---|---|

The equations for f, FFL, and δ are defined as follows:

| f=−1k, | (6) |
|---|---|

| FFL=−(1-tnk2)k, | (7) |
|---|---|

| δ=FFL−f=tnk2k. | (8) |
|---|---|

#### 2.2.2. First-Order Design of the Three Lenses

The proposed lens design comprised three lenses, as shown in Figure 3. The symbols P1, P1’, P2, P2’, P3, and P3’ are defined as the first and second principal points of the first, second, and third lenses. k1, k2, and k3 are the refractive powers of the first, second, and third lenses, respectively. k31 is the refractive power of the first surface of the third lens, and k is the refractive power of the three-lens group. H1, h2, and h3 are the heights of the marginal ray on the principal plane of the first, second, and third lenses, respectively. Here, t1 is the distance from the vertex of the second surface of the first lens to the vertex of the first surface of the second lens, while t2 is the distance from the vertex of the second surface of the second lens to the vertex of the first surface of the third lens. The lens distance signs include positive and negative: negative to the left, and positive to the right. δ1, δ2, and δ3 indicate the distances from the vertex of the first surface to the first principal planes of the first, second, and third lenses, respectively; δ1’, δ2′, and δ3′ indicate the distances from the vertex of the second surface to the second principal planes of the first, second, and third lenses, respectively; d1 is the distance from the second principal plane of the first lens to the first principal plane of the second lens; and d2 is the distance from the second principal plane of the second lens to the first principal plane of the third lens.

| d1 = −δ1′ + t1 + δ2, | (9) |
|---|---|

| d2 = −δ2′ + t2 + δ3. | (10) |
|---|---|

Figure 3.

First-order design of the three-lens group.

In addition, BFL3 is the back focal length of the third lens and EFL3 is the effective focal length of the third lens. t3 is the center thickness of the third lens. n3 is the refractive index of the third lens. k31 is the refracting power of the first surface for the third lens and k3 is the refracting power of the third lens. Thus, the distance, δ3′, from the vertex of the second surface to the second principal plane of the third lens is given by:

| δ’3=BFL3−EFL3=−t3n3k31k3 | (11) |
|---|---|

where BFL is the back focal length of the three-lens group. EFL is the effective focal length of the three-lens design (EFL = 1/k). B is the distance from the second principal plane of the third lens to the image space focus point of the three lenses. A is the distance from the second principal plane of the third lens to the second principal point of the three-lens group.

| B=(1-d1k1−d2k12)k, | (12) |
|---|---|

| A=B-EFL=−(d1k1+d2k12)k, | (13) |
|---|---|

where k12 is the refracting power of the group of the first and second lenses, and k12 = k1 + k2 − d1k1k2. Therefore, the distance, δ′, from the vertex of the last surface to the second principal plane of the three-lens group is expressed as:

| δ’=A+δ3’=-(d1k1+d2k12)k−t3n3k31k3 | (14) |
|---|---|

### 2.3. Relative Illumination

The relative illuminance value is related to the solid angle on the imaging surface, the surface transmittance, and the internal transmittance of the lens system.

#### 2.3.1. Definition of Solid Angle

The definition of a circular solid angle is as follows:

| Ω=πn02sin2θ0=πNA2, | (15) |
|---|---|

where n0 is the refractive index in the medium, θ0 is the angle between the marginal and chief rays, and NA is the numerical aperture.

If the angle, θX, between the marginal ray in the horizontal direction and the chief ray is different from the angle, θY, between the marginal ray in the vertical direction and the chief ray, then the solid angle is an elliptical solid angle, which can be expressed as follows:

| Ω=πn02sinθXsinθY=πNAXNAY, | (16) |
|---|---|

where NAX and NAY are the numerical apertures in the horizontal and vertical directions, respectively.

Five reference rays, R1, R2, R3, R4, and R5, were defined using the Code V optical software [14], as shown in Figure 4. In Figure 4a, R1, which is the chief ray, enters the center point of the entrance pupil. The angle, θ, between the chief ray in the object space and optical axis is the semi-field angle. R2 indicates the marginal ray, which enters normally above the entrance pupil (+Y); R3 is the marginal ray, which enters normally under the entrance pupil (−Y); R4 is the marginal ray, which enters normally to the left of the entrance pupil (+X); and R5 is the marginal ray, which enters normally to the right of the entrance pupil (−X). The semi-field angle is θ = 0°. The five reference rays, R1, R2, R3, R4, and R5, exit onto the image plane, as shown in Figure 4b, where the angles, θ1, between the marginal rays (R2, R3, R4, and R5) and chief ray (R1) are all the same. The image space on-axis numerical aperture, NA0, is:

| NA0=nsinθ1, | (17) |
|---|---|

where n is the refractive index in the image space medium.

Figure 4.

Reference rays: (a) definition of reference ray; (b) on-axis reference ray imaging distribution.

The reference rays on the image plane when the semi-field angle is θ ≠ 0° are shown in Figure 5. Figure 5a shows reference rays R1, R2, and R3 in the Y-direction. The three rays are coplanar, where the different directional cosines for R1, R2, and R3 are R1(L1, M1, N1), R2(L2, M2, N2), and R3(L3, M3, N3), respectively. The directional cosine is the unit vector, where Θ is the angle between the chief ray and the optical axis in the image space. If θ2 is the angle between R2 and R3, then:

| θ2=cos−1L2L3+M2M3+N2N3L22+M22+N22L32+M32+N32 =cos-1L2L3+M2M3+N2N3. | (18) |
|---|---|

Figure 5.

Reference rays on image plane: (a) Y-direction reference rays; (b) X-direction reference rays.

The numerical aperture, NAY, in the Y-direction is expressed as follows:

| NAY=nsinθ22. | (19) |
|---|---|

As R1, R4, and R5 are not coplanar in the X-direction, but R4 is coplanar with R5, then, if θ3 is the angle between R4 and R5, the equation for finding θ3, as shown in Figure 5b, is:

| θ3=cos−1L4L5+M4M5+N4N5. | (20) |
|---|---|

The numerical aperture NAX in the X-direction is expressed as:

| NAX=nsinθ32. | (21) |
|---|---|

The design of the same lens on a planar and a curved image plane is shown in Figure 6. Figure 6a shows the incident angle and distance relation of the chief ray on the planar image plane when the semi-field angle is θ ≠ 0°. It can be seen that, when the chief ray trace enters the planar image plane, where Θ is the exit angle of the chief ray in the image space and Θ’ is the incident angle of the chief ray on the planar image plane, Θ’ = Θ. As can be seen in Figure 6b, when the chief ray trace enters the curved image plane, the exit angle, Θ, of the chief ray is not equal to the incident angle, Θ′, on the curved image plane, i.e., Θ’ ≠ Θ, and Θ’ < Θ. The distance covered by the chief ray in the image space from the last plane of the lens to the curved image plane is shorter than the distance to the planar image plane. The numerical apertures NAX and NAY create a sinusoidal angle between the marginal and chief rays in the image space; thus, when the exit pupil aperture (Dex) is fixed, the shorter the distance from the chief ray to the image plane, the larger the numerical apertures NAX and NAY will be. Therefore, the curved image plane design has larger NAX and NAY values than the planar image plane design.

Figure 6.

Relation of the incident angle to the distance between the chief ray and image plane for the (a) planar image plane and (b) curved image plane.

The solid angles on the image plane are classified as either ordinary or projected solid angles, as shown in Figure 7.

Figure 7.

Ordinary and projector solid angles: (a) ordinary solid angle Ωθ=0. is a circular solid angle; (b) ordinary solid angle Ωθ is an elliptical solid angle, and the projected solid angle is Ωθ′; then, Ωθ′ = ΩθcosΘ.

When the semi-field angle is θ = 0°, the chief ray is imaged at the center point of the image planar plane on the optical axis, and the chief ray is perpendicular to the image plane, meaning that the angle of the chief ray, Θ, in the image space is 0°, as shown in Figure 7a, and the ordinary solid angle is Ωθ=0. The ordinary solid angle is symmetric, that is, a circular solid angle. When the semi-field angle is θ ≠ 0°, the image of the chief ray appears at some height on the image plane. The ordinary solid angle, Ωθ, becomes asymmetric, that is, an elliptical solid angle. The angle between the chief ray in the image space and the optical axis is Θ, and the incident angle of the chief ray on the planar image plane is Θ. The ordinary solid angle, Ωθ, projected in the vertical direction of the image plane is defined as projected solid angle Ωθ′; then, Ωθ′ = ΩθcosΘ, as shown in Figure 7b. If the image plane is a curved image surface and the incident angle of the chief ray on the planar image plane is Θ′, then Θ′ ≠ Θ. The projected solid angle Ωθ′ is Ωθ′ = ΩθcosΘ′.

#### 2.3.2. Surface Transmittance

An anti-reflection thin film was coated on the surface of the lens to improve the surface transmittance. The transmittance of light on the surface was different for S-polarized light and P-polarized light. In this paper, the surface of each lens was coated with a layer of magnesium fluoride (MgF2), which had a refractive index of 1.38, the optical thickness of the quarter central wavelength (λ/4). The S-polarized light reflectance [15] is:

| RS=An0cosθ+BnSn0cosθScosθ−C−DnScosθSAn0cosθ+BnSn0cosθScosθ+C+DnScosθS2, | (22) |
|---|---|

where nS is the refractive index of the lens; n0 is the refractive index of air; θ is the incident angle of the chief ray of the center wavelength from the air into the thin film layer; and the ABCD matrix is a single-layer film transfer matrix, as shown in Equation (23):

| M=ABCD=cosα−ipsinα−ipsinαcosα, | (23) |
|---|---|

where α = klcosβ and p = ncosβ; k is the wave number of the reference wavelength light; l is the path length of the chief ray of the reference wavelength light in the film; n is the refractive index of the magnesium fluoride film; and β is the angle of the chief ray of the reference wavelength light in the film. The P-polarized light reflectance [15] is as follows:

| RP=−An0cosθS−BnSn0+CcosθScosθ+DnScosθAn0cosθS+BnSn0+CcosθScosθ+DnScosθ2, | (24) |
|---|---|

where ABCD is a single-layer film transfer matrix, as shown in Equation (23), and α = klcosβ and p = n/cosβ. If the light is unpolarized, the surface reflectance of the unpolarized light is the average of the reflectance of the S-polarized (RS) and P-polarized (RP) lights; Rθ = (RS + RP)/2. The surface transmittance is STθ; STθ = 1 − Rθ.

#### 2.3.3. Internal Transmittance

The influence of the surface transmittance was not considered in the internal transmittance. The internal transmittance of the lens was τd, and a decrease in transmittance was caused by the absorption inside the lens.

The value of τd was related to the material and thickness of the lens. The SCHOTT glass company provided internal transmittance data for only 10 and 25 mm thick lenses at different wavelengths. The internal transmittance for lenses of different thicknesses were obtained, assuming that the half field angle, θ, was zero, the path length, d0, of the chief ray in the lens and its internal transmittance was τd0, while the other half field angle, θ, took the path length, dθ, in the lens of the same material. The internal transmittance, τdθ, can be calculated by Equation (25) [16]:

| τdθ=τd0(dθ/d0). | (25) |
|---|---|

#### 2.3.4. Relative Illumination Equation

The relative illuminance was defined as the ratio of the illuminance at any point to the illuminance at the center point on the image plane; so, the projected solid angle of the light converged on the image surface under different viewing angles.

If the exit pupil surface was Lambertian, when the half field angle θ = 0°, the luminance emitted at the exit pupil was L0 , its solid angle Ω0 was a circular solid angle, and the illuminance at the center point of the image surface was E0 . Similarly, when θ was the maximum half field angle, the luminance emitted at the exit pupil surface was Lθ , Lθ = L0, its solid angle, Ωθ’ , was the ellipse solid angle, and the illuminance at the edge of the image surface was Eθ .

The illumination equations for the optical system are listed below:

| E0=L0Ω0∏i=1nST0i∏i=1mτd0i, | (26) |
|---|---|

| Eθ=LθΩ′θ∏i=1nSTθi∏i=1mτdθi=LθΩθcosΘ′∏i=1nSTθi∏i=1mτdθi, | (27) |
|---|---|

where n is the total number of lens surfaces, n = 6; m is the total number of lenses, m = 3. The relative illumination is expressed in Equation (28):

| RI=EθE0=NAYNAXcosΘ′(∏i=1nSTθi)(∏i=1mτdθi)NA02(∏i=1nST0i)(∏i=1mτd0i). | (28) |
|---|---|

The relative illumination, RI, represented by the angle between the marginal and chief rays on the image plane is expressed as follows:

| RI=sinθ22sinθ32cosΘ′(∏i=1nSTθi)(∏i=1mτdθi)sin2θ1(∏i=1nST0i)(∏i=1mτd0i). | (29) |
|---|---|

## 3. Design Results

For the curved image plane lens design, a two-megapixel sensor from Toshiba T4K71 was used in the curved image plane simulation. The effective area was 2.159 mm × 1.219 mm and the pixel size was 1.12 μm × 1.12 μm. The proposed three-lens design had three aspherical lenses with six aspherical surfaces. The aspheric surfaces can be defined by the following formula:

| Zr=Cvr21+1−1+KCv2r2+Ar4+Br6+Cr8+Dr10, | (30) |
|---|---|

where Z(r) is the sag of the surface parallel to the optical axis (at distance r from the axis); r is the radial distance from the optical axis; Cv is the curvature, the inverse of the radius of curvature; K is the conic constant; and A, B, C, and D indicate the fourth-, sixth-, eighth-, and tenth-order aspheric coefficients, respectively.

The lens design data and the values of the aspherical coefficients of the three-lens design are shown in Table 1 and Table 2, respectively. The three-lens layout with the curved image plane is shown in Figure 8. The effective focal length (EFL) is 1.984 mm, the half field angle is θ = 32°, and the image height is h = 1.2397 mm.

### Table 1.

Lens data for the curved image plane design.

| SurfaceNo. | Surface Type | Radius (mm) | Thickness (mm) | Glass | Full Aperture |
|---|---|---|---|---|---|
| Object |  | Infinity | Infinity |  |  |
| 1 | Asphere | 0.60809 | 0.32193 | 48,656.84468(N-FK51A) | 1.03479 |
| 2 | Asphere | 1.71796 | 0.15826 |  | 0.86572 |
| Stop |  | Infinity | 0.18291 |  | 0.56611 |
| 4 | Asphere | 2.05032 | 0.15000 | 75,620.27580 (SF4) | 0.78493 |
| 5 | Asphere | 1.48313 | 0.42407 |  | 0.96893 |
| 6 | Asphere | 2.22951 | 0.26284 | 68,893.31250 (P-SF8) | 1.78978 |
| 7 | Asphere | 1.50771 | 0.50000 |  | 1.89707 |
| Image |  | −3.72562 | 0.00000 |  | 2.25493 |

### Table 2.

The aspheric coefficients of the three-lens design.

| Surface No. | K | A | B | C | D |
|---|---|---|---|---|---|
| 1 | −5.0530 × 10^−1 | 1.5254 × 10^−1 | 1.44297 | −4.21545 | 1.3683 × 10^1 |
| 2 | 3.18955 | 1.7895× 10^−3 | 1.2202 × 10^−1 | −9.9545 × 10^−1 | −5.2982 × 10^−1 |
| 4 | 2.70553 | −6.4165 × 10^−1 | −5.88438 | 3.1152 × 10^1 | −1.8758 × 10^2 |
| 5 | 5.65199 | −4.7730 × 10^−1 | −1.51130 | −2.27032 | 2.8802 × 10^−1 |
| 6 | −1.000 × 10^2 | −5.7731 × 10^−1 | 7.0377 × 10^−1 | −2.1970 × 10^−1 | −4.5454 × 10^−2 |
| 7 | −8.5819 × 10^1 | −3.9086 × 10^−1 | −5.8701 × 10^−2 | 1.4844 × 10^−1 | −7.1665 × 10^−2 |

### Figure 8.

Three-lens design with a curved image plane.

### 3.1. Lens Length

The lens length is the lens group length plus BFL. In this work, the lens design was created by using Code V optical software, and the optimization settings mainly focused on a lens length = 2 mm and a BFL ≤ 0.5 mm. At the beginning, it was difficult to meet the requirements for the optimization. When considering the first-order design of the lens length and the optimized lens design, the δ′ negative length must be increased and the lens length must be shortened, since the length of δ′ is expressed as in Equation (14) and the values and optimizations of d1, d2, k1, k12, k31, k3, t3, and n3 are controlled. Therefore, during the optimization process, it was easy to increase the negative value, δ′, resulting in a decrease in the BFL, a decrease in the lens length, and a decrease in the relative lens group length. Finally, a three-lens design with a lens length of 2 mm, BFL of 0.5 mm, and a length group length of 1.5 mm was obtained. When the second principal plane position (P′) of the system was moved closer towards the object space, as shown in Table 3, then δ′ = −1.48405 mm. The lens group length was shortened to 1.5 mm and the lens length was shortened to 2.00 mm.

#### Table 3.

Relevant parameter data for controlling δ′.

|  | δ′ = −1.48405 mm |
|---|---|
| k | 0.50403 (1/mm) | k12 | 0.51154 (1/mm) |
| d1 | 0.99592 mm | n3 | 1.68893 |
| d2 | 0.73646 mm | t3 | 0.26284 mm |
| k1 | 0.56600 (1/mm) | k31 | 0.30901 (1/mm) |
| k2 | −0.12483 (1/mm) | k3 | −0.12596 (1/mm) |

### 3.2. Relation Illumination

The relative illuminance was related to the projected solid angle, surface transmittance, and internal transmittance.

#### 3.2.1. Projected Solid Angle

When the half field angle θ = 0°, the chief ray angle, Θ, in the image space was zero, and the direction cosines of the reference rays R1 and R2 were (0, 0, 1), (0, −0.18469, 0.98280), respectively; then, θ1 = cos^−1(L1L2 + M1M2 + N3N2) = 10.6421°, the numerical aperture NA0 = nsinθ1 = 0.18467, and the numerical aperture was equal in the X- or Y-directions, that is, NA1 = NAX = NAY. Therefore, the solid angle Ω0=πNA02 = 0.10714 sr. When the half field angle θ = 32°, the incident angle of the chief ray, R1, in the image space on the curved image plane Θ = 8.54314°, and the direction cosines of reference rays R2 and R3 were (0, 0.31643, 0.94862), (0, 0.56835, 0.82279), respectively. θ2 = cos^−1(L2L3 + M2M3 + N2N3) = 16.18679°; the numerical aperture was NAY = nsin(θ2/2) = 0.14079. The direction cosines of reference rays R4 and R5 were (−0.17266, 0.42993, 0.88620) and (0.17266, 0.42993, 0.88620), respectively; θ3 = cos^−1(L4L5 + M4M5 + N4N5) = 19.88447°. Then, the numerical aperture was NAX = nsin(θ3/2) = 0.17266 and the ordinary solid angle was calculated as follows: Ω32 = πNAXNAY = 0.07637 sr; so, the projected solid angle Ω′32 = Ω32cosΘ′ = 0.07552 sr. Table 4 shows the projected solid angle results for different viewing angles, θ = 0, 5°, 10°, 15°, 20°, 25°, 32°, when the reference wavelength is 587.56 nm.

Table 4.

Projected solid angles at different field angles with a reference wavelength of 587.56 nm.

| θ | Θ | NAX | NAY | Ω | Ω′ |
|---|---|---|---|---|---|
| 0 | 0 | 0.18469 | 0.18467 | 0.10714 sr | 0.10714 sr |
| 5° | 5.24354° | 0.18630 | 0.18894 | 0.11058 sr | 0.11012 sr |
| 10° | 9.79328° | 0.18702 | 0.19080 | 0.11210 sr | 0.11047 sr |
| 15° | 13.71356° | 0.18461 | 0.18330 | 0.10630 sr | 0.10327 sr |
| 20° | 16.20176° | 0.18099 | 0.17599 | 0.10007 sr | 0.09609 sr |
| 25° | 15.66270° | 0.17740 | 0.16322 | 0.09097 sr | 0.08759 sr |
| 32° | 8.54314° | 0.17266 | 0.14080 | 0.07637 sr | 0.07552 sr |

For reference wavelengths of 656.27, 587.56, and 486.13 nm, the projected solid angles at different half field angles of 0°, 5°, 10°,15°, 20°, 25°, and 32° were calculated; the average values are shown in Table 5.

Table 5.

Projected solid angles at different reference wavelengths and field angles.

| Half Field Angleθ | Projected Solid Angle |
|---|---|
| 656.27 nm | 587.56 nm | 486.13 nm | Average |
| 0° | 0.10638 | 0.10717 | 0.10862 | 0.10739 |
| 5° | 0.10931 | 0.11012 | 0.11163 | 0.11035 |
| 10° | 0.10973 | 0.11047 | 0.11184 | 0.11068 |
| 15° | 0.10268 | 0.10327 | 0.10435 | 0.10344 |
| 20° | 0.09563 | 0.09609 | 0.09695 | 0.09622 |
| 25° | 0.08730 | 0.08759 | 0.08815 | 0.08768 |
| 32° | 0.07534 | 0.07552 | 0.07596 | 0.07561 |

#### 3.2.2. Surface Transmittance

The curved image plane lens design included three lenses, so there were seven surfaces, including the aperture stop. The third surface was the aperture stop position, located between the first and second lenses, and its s-polarized and p-polarized reflectances were both zero, so they can be ignored, as shown in Table 6. Table 6 also shows the s-polarized reflectance, p-polarized reflectance, un-polarized reflectance, surface transmittances, and total surface transmittances when the reference wavelength is 587.56 nm at a field angle of 0 degrees on each surface of the lens. Table 7 shows the surface transmittance and the average values at different half field angles of 0°, 5°, 10°, 15°, 20°, 25°, and 32° when the wavelengths are 656.27, 587.56, and 486.13 nm.

Table 6.

Surface transmittances of each surface with a wavelength of 587.56 nm and field angle of 0 degrees.

| SurfaceNo. | GlassMaterial | s-Polarized Reflectance | p-Polarized Reflectance | un-Polarized Reflectance | Surface Transmittance |
|---|---|---|---|---|---|
| 1 | N-FK51A | 0.01518 | 0.01518 | 0.01518 | 0.98482 |
| 2 | air | 0.01518 | 0.01518 | 0.01518 | 0.98482 |
| 4 | SF4 | 0.00166 | 0.00166 | 0.00166 | 0.99834 |
| 5 | air | 0.00166 | 0.00166 | 0.00166 | 0.99834 |
| 6 | P-SF8 | 0.00360 | 0.00360 | 0.00360 | 0.99640 |
| 7 | air | 0.00360 | 0.00360 | 0.00360 | 0.99640 |
| Total |  | 0.95970 |

Open in a new tabTable 7.

Surface transmittances and average values at different wavelengths and field angles.

| Half Field Angle | Surface Transmittance |
|---|---|
| 656.27 nm | 587.56 nm | 486.13nm | Average |
| 0° | 0.95010 | 0.95970 | 0.92751 | 0.94569 |
| 5° | 0.94998 | 0.95969 | 0.92775 | 0.94573 |
| 10° | 0.94964 | 0.95950 | 0.92789 | 0.94560 |
| 15° | 0.94882 | 0.95882 | 0.92731 | 0.94491 |
| 20° | 0.94667 | 0.95710 | 0.93105 | 0.94490 |
| 25° | 0.93938 | 0.95161 | 0.92347 | 0.93810 |
| 32° | 0.88188 | 0.89806 | 0.87549 | 0.88514 |

#### 3.2.3. Internal Transmittance

The lens data used in this study can be obtained from SCHOTT Glass Lens Co., Ltd.(Mainz, Germany). They provided the internal transmittance data for 10 mm thickness lenses at different wavelengths. The internal transmittances obtained at 656.27, 587.56, and 486.13 nm are shown in Table 8.

Table 8.

Internal transmittances measured for a 10 mm sample thickness.

| Glass Materials | Internal Transmittance |
|---|---|
| Wavelength | 656.27 nm | 587.56 nm | 486.13 nm |
| N-FK51A | 0.9980 | 0.9980 | 0.9980 |
| N-SF4 | 0.9980 | 0.9980 | 0.9965 |
| P-SF8 | 0.9940 | 0.9940 | 0.9892 |

The three-lens group design consisted of three glass materials. The thickness of the N-FK51A lens was 0.32193 mm, the thickness of the N-SF4 lens was 0.15 mm, and the thickness of the P-SF8 lens was 0.26284 mm. Using the data in Table 9 and Equation (25), the internal transmittance of different lenses can be deduced for a field angle of 0° and at the wavelength of 587.56 nm. Table 10 shows the internal transmittance and average values at different half field angles of 0°, 5°, 10°, 15°, 20°, 25°, and 32° when the wavelengths are 656.27, 587.56, and 486.13 nm.

Table 9.

Internal transmittances for a wavelength of 587.56 nm and a field angle of 0°.

| Lens No. | Glass Materials | Thickness (mm) | Internal Transmittance |
|---|---|---|---|
| 1 | N-FK51A | 0.32193 | 0.99994 |
| 2 | N-SF4 | 0.15000 | 0.99997 |
| 3 | P-SF8 | 0.26284 | 0.99984 |
| Total |  | 0.99975 |

Open in a new tabTable 10.

Internal transmittances and average at different wavelengths and field angles.

| Semi Field Angle | Internal Transmittance |
|---|---|
| 656.27 nm | 587.56 nm | 486.13 nm | Average |
| 0° | 0.99975 | 0.99975 | 0.99960 | 0.99970 |
| 5° | 0.99981 | 0.99989 | 0.99940 | 0.99970 |
| 10° | 0.99981 | 0.99989 | 0.99938 | 0.99969 |
| 15° | 0.99981 | 0.99988 | 0.99937 | 0.99969 |
| 20° | 0.99981 | 0.99982 | 0.99936 | 0.99966 |
| 25° | 0.99981 | 0.99988 | 0.99938 | 0.99969 |
| 32° | 0.99981 | 0.99984 | 0.99963 | 0.99976 |

#### 3.2.4. Calculations and Comparisons of the Relative Illuminance

The relative illuminance can be calculated from the defined projected solid angles, surface transmittances, and internal transmittance. The results are shown in Table 11.

Table 11.

Relative illuminances and averages at different wavelengths and field angles.

| Semi Field Angle | Relative Illuminance |
|---|---|
| 656.27 nm | 587.56 nm | 486.13 nm | Average |
| 0° | 100.00% | 100.00% | 100.00% | 100.00% |
| 5° | 102.75% | 102.77% | 102.78% | 102.77% |
| 10° | 103.10% | 103.07% | 102.99% | 103.05% |
| 15° | 96.40% | 96.29% | 96.03% | 96.24% |
| 20° | 89.57% | 89.43% | 89.57% | 89.53% |
| 25° | 81.14% | 81.05% | 80.78% | 80.99% |
| 32° | 65.74% | 65.95% | 66.01% | 65.90% |

To demonstrate the correctness of the results of this study, the relative illuminance was compared with the relative illuminance obtained by the optical software CODE V, as shown in Figure 9. As the results show, the values for the relative illuminance presented in this paper are similar to the simulated values obtained by using the CODE V software.

Figure 9.

Comparison between the relative illuminance calculated by the formula and the relative illuminance simulated by CODE V software.

### 3.3. Image-Quality Analysis of the Three-Lens Design with a Curved Image Plane

Figure 10a shows the three-lens design with a curved image plane, where the radius of curvature of the curved image plane is −3.725 mm. Figure 10b shows the MTF curve diagram, where the minimum value of MTF is 0.52 in the tangential direction with a semi-field angle of 32°. Figure 10c shows the lateral-color curve diagram. The red curve represents the lateral color from the short wavelength (486.1 nm) to the long wavelength (656.3 nm); the maximum lateral color is 2.12 μm. The green curve represents the lateral color from the short wavelength (486.1 nm) to the reference wavelength (587.6 nm); the maximum lateral color is 1.60 μm. Figure 10d shows the optical distortion curve diagram, where the maximum optical distortion is −1.01%.

#### Figure 10.

Curved image plane lens design and image-quality analysis: (a) three-lens design diagram; (b) MTF; (c) lateral color; (d) optical distortion.

## 4. Conclusions

The relationship between the parameters of lens length and the three-lens design was derived to obtain the short lens length. A shorter back focal length and smaller lens group length were required. The shorter the lens length, the greater the astigmatism and field curvature. However, optimizing the curvature radius of the image plane can reduce the astigmatism and field curvature results, as well as improve the lens quality.

The relative illuminance was related to the projected solid angle of the image plane, the surface transmittance, and the internal transmittance of the three-lens design. We proposed these design methods to achieve the objectives. Using a curved image plane can increase the projected solid angle of the image surface; using an AR coating on the surface of the lens can improve the surface transmittance; and reducing the thickness of the lens can improve the internal transmittance of the lens. The abovementioned three methods can jointly improve the relative illumination of three-lens designs.

## Acknowledgments

The authors are grateful to the National Science and Technology Council (NSTC) of Taiwan for supporting of this research.

## Author Contributions

Conceptualization: W.-S.S. and C.-L.T.; writing—original draft: W.-S.S.; writing—review and editing: C.-L.T.; validation: W.-S.S. and Y.-H.L.; optical simulation: Y.-H.L.; software analysis: G.-E.H.; data curation: Y.-S.H. and Y.-L.S. All authors have read and agreed to the published version of the manuscript.

## Data Availability Statement

Data are contained within the article.

## Conflicts of Interest

The authors declare no conflicts of interest.

## Funding Statement

This study was supported in part by the National Science and Technology Council (NSTC), R.O.C., under project number NSTC 112-2221-E-008-082. This research was also supported by the FCU/CSMU Project No. 22H00319.

## Footnotes

Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to people or property resulting from any ideas, methods, instructions or products referred to in the content.

## References

1.Gaoa W., Xub Z., Hanb X., Pan C. Recent advances in curved image sensor arrays for bioinspired vision system. Nano Today. 2022;42:101366. doi: 10.1016/j.nantod.2021.101366. [DOI] [Google Scholar]

2.Gaschet C., Jahn W., Chambion B., Hugot E., Behaghel T., Lombardo S., Lemared S., Ferrari M., Caplet S., Gétin S., et al. Methodology to design optical systems with curved sensors. Appl. Opt. 2019;58:973–978. doi: 10.1364/AO.58.000973. [DOI] [PubMed] [Google Scholar]

3.Swain P., Channin D.J., Taylor G.C., Lipp S.A., Mark D.S. Curved CCDs and their application with astronomical telescopes and stereo panoramic cameras; Proceedings of the Sensors and Camera Systems for Scientific, Industrial, and Digital Photography Applications V; San Jose, CA, USA. 19–21 January 2004. [Google Scholar]

4.Rim S.B., Catrysse P.B., Dinyari R., Huang K., Peumans P. The optical advantages of curved focal plane arrays. Opt. Express. 2008;16:4965–4971. doi: 10.1364/OE.16.004965. [DOI] [PubMed] [Google Scholar]

5.Iwert O., Delabre B. The challenge of highly curved monolithic imaging detectors; Proceedings of the High Energy, Optical, and Infrared Detectors for Astronomy IV; San Diego, CA, USA. 27–30 June 2010. [Google Scholar]

6.Dumas D., Fendler M., Baier N., Primot J., Le Coarer E. Curved focal plane detector array for wide field cameras. Appl. Opt. 2012;51:5419–5424. doi: 10.1364/AO.51.005419. [DOI] [PubMed] [Google Scholar]

7.Itonaga K., Arimura T., Matsumoto K., Kondo G., Terahata K., Makimoto S., Baba M., Honda Y., Bori S., Kai T., et al. A novel curved CMOS image sensor integrated with imaging system; Proceedings of the 2014 Symposium on VLSI Technology (VLSI-Technology): Digest of Technical Papers; Honolulu, HI, USA. 9–12 June 2014. [Google Scholar]

8.Reshidko D., Sasian J. Optical analysis of miniature lenses with curved imaging surfaces. Appl. Opt. 2015;54:E216–E223. doi: 10.1364/AO.54.00E216. [DOI] [PubMed] [Google Scholar]

9.Chen X., Gere D.S., Waldon M.C. Small form Factor High-Resolution Camera. No. 9244253 B2. U.S. Patent. 2016 January 26;

10.Guenter B.K., Emerton N. Lenses for Curved Sensor Systems. No 9,465,191. U.S. Patent. 2016 October 11;

11.Gaschet C., Chambion B., Getin S., Moulin G., Vandeneynde A., Caplet S., Henry D., Hugot E., Jahn W., Behaghel T., et al. Curved sensors for compact high-resolution wide field designs; Proceedings of the SPIE Optical Engineering + Applications; San Diego, CA, USA. 6–10 August 2017. [Google Scholar]

12.Zuber F., Chambion B., Gaschet C., Caplet S., Nicolas S., Charrière S., Henry D. Tolerancing and characterization of curved image sensor systems. Appl. Opt. 2020;59:8814–8821. doi: 10.1364/AO.400950. [DOI] [PubMed] [Google Scholar]

13.Sun W.S., Tien C.L., Pan J.W., Huang K.C., Chu P.Y. Simulation of autofocus lens design for a cell phone camera with object distance from infinity to 9.754 mm. Appl. Opt. 2015;54:E203–E209. doi: 10.1364/AO.54.00E203. [DOI] [PubMed] [Google Scholar]

14.Synopsys Inc. Code V Electronic Document Library, Version 10.5. Lens System Setup for Reference Manuals; CvberArk Software Ltd.; Massachusetts, NE, USA: 2012. Chapter 1. [Google Scholar]

15.Fowles G.R. Introduction to Modern Optics. 2nd ed. Holt Rinehart and Winston Inc.; Austin, TX, USA: 1975. [Google Scholar]

16.Schott . Schott Technical information. Schott Inc.; Mainz, Germany: 2005. Schott: TIE-35 Transmittance of Optical Glass. [Google Scholar]
